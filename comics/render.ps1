# Windows PowerShell, System.Drawing and the fonts listed in lettering.json.
param([string]$Comic, [switch]$Check)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$layout = Get-Content -Raw -Encoding UTF8 (Join-Path $PSScriptRoot 'lettering.json') | ConvertFrom-Json
$format = [Drawing.StringFormat]::GenericTypographic

function Add-LetteringBlock($canvas, $box, $locale) {
    $face = $layout.fonts.$locale
    $lines = $box.$locale -split '\|'
    $font = [Drawing.FontFamily]::new($face)
    $path = [Drawing.Drawing2D.GraphicsPath]::new()
    $brush = [Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($box.color))
    $matrix = [Drawing.Drawing2D.Matrix]::new()
    try {
        $y = 0
        foreach ($line in $lines) {
            $row = [Drawing.Drawing2D.GraphicsPath]::new()
            $shift = [Drawing.Drawing2D.Matrix]::new()
            try {
                $row.AddString($line, $font, [int][Drawing.FontStyle]::Bold, 100,
                    [Drawing.PointF]::Empty, $format)
                $rect = $row.GetBounds()
                $shift.Translate(-$rect.X - $rect.Width / 2, $y - $rect.Y)
                $row.Transform($shift)
                $path.AddPath($row, $false)
                $y += $rect.Height + 19
            } finally { $row.Dispose(); $shift.Dispose() }
        }
        $bounds = $path.GetBounds()
        $scale = [Math]::Min($box.width / $bounds.Width, $box.height / $bounds.Height)
        $scale = [Math]::Min($scale, $box.maxSize / 100.0)
        $matrix.Translate($box.x, $box.y)
        $matrix.Rotate($box.angle)
        $matrix.Scale($scale, $scale)
        $matrix.Translate(0, -$bounds.Height / 2)
        $path.Transform($matrix)
        $canvas.FillPath($brush, $path)
    } finally { $font.Dispose(); $brush.Dispose(); $matrix.Dispose(); $path.Dispose() }
}

function Write-ComicPng($bitmap, $file) {
    if ($Check) {
        $stream = [IO.MemoryStream]::new()
        try {
            $bitmap.Save($stream, [Drawing.Imaging.ImageFormat]::Png)
            $stream.Position = 0
            if ((Get-FileHash -InputStream $stream).Hash -ne (Get-FileHash -LiteralPath $file).Hash) {
                throw "Stale render or different local font/renderer: $file"
            }
        } finally { $stream.Dispose() }
    } else {
        $bitmap.Save($file, [Drawing.Imaging.ImageFormat]::Png)
    }
}

$items = $layout.pages.PSObject.Properties | Where-Object { !$Comic -or $_.Name -eq $Comic }
if (!$items) { throw "Unknown comic: $Comic" }
foreach ($item in $items) {
    $id = $item.Name
    $base = [Drawing.Bitmap]::new((Join-Path $PSScriptRoot "art/$id.png"))
    try {
        foreach ($locale in 'en','zh-CN') {
            $layer = [Drawing.Bitmap]::new($base.Width, $base.Height)
            $output = [Drawing.Bitmap]::new($base.Width, $base.Height)
            $ink = [Drawing.Graphics]::FromImage($layer)
            $page = [Drawing.Graphics]::FromImage($output)
            try {
                $ink.SmoothingMode = 'AntiAlias'
                $ink.ScaleTransform(($base.Width / 1774.0), ($base.Height / 887.0))
                foreach ($box in $item.Value) { Add-LetteringBlock $ink $box $locale }
                $page.DrawImageUnscaled($base, 0, 0)
                $page.DrawImageUnscaled($layer, 0, 0)
                $page.Flush()
                $file = if ($locale -eq 'en') { "en/$id.png" } else { "$id.png" }
                Write-ComicPng $layer (Join-Path $PSScriptRoot "lettering/$id.$locale.png")
                Write-ComicPng $output (Join-Path $PSScriptRoot $file)
                Write-Output $file
            } finally { $page.Dispose(); $ink.Dispose(); $output.Dispose(); $layer.Dispose() }
        }
    } finally { $base.Dispose() }
}
$format.Dispose()
