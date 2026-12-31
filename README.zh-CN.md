<h1 align="center">🧭 清朗职场</h1>

<p align="center"><strong>用工程记录核对群聊里的说法，让每一份技术贡献都说得清。</strong></p>

<p align="center"><a href="README.md">English</a> &nbsp;|&nbsp; <strong>简体中文</strong></p>

<p align="center">
  <a href="#narrative"><img src="assets/narrative.zh-CN.svg" alt="叙事操纵核查"></a>
  <a href="#credit"><img src="assets/credit.zh-CN.svg" alt="权责与贡献"></a>
  <a href="examples/replay.py"><img src="assets/replay.zh-CN.svg" alt="回放脚本"></a>
  <a href="examples/countermoves.zh-CN.md"><img src="assets/cases.zh-CN.svg" alt="四种后续情境"></a>
</p>

<p align="center">
  <a href="#start">🚀 快速开始</a> ·
  <a href="examples/narrative.zh-CN.md">💬 群聊复盘</a> ·
  <a href="evals/checks.zh-CN.md">🧪 行为测试</a> ·
  <a href="AGENTS.md#zh">📖 项目原则</a>
</p>

---

<a id="narrative"></a>

## 01　叙事操纵 ｜ 他删了持仓版本检查，转身说我的架构没考虑乱序

![券商灾备演练，旧快照覆盖持仓。阿程向主管汇报后，架构师被要求整改。](comics/01-narrative.png)

**自营盘，股指期货灾备演练。** 一笔买开成交后，账本是 120 手。备中心先显示 120，快照灌完却只剩 20。小晴拦下了同事的性能优化 PR，给出了保留批量吞吐的修法。

> **14:13　主管**　我就问一句，这次改之前，备中心也会少这 100 手吗？
>
> **14:15　阿程**　她上周的图里就有快照比实时晚到。这个窗口在我接手之前就有，跟这次做不做批量没关系。我们现在得从架构上解决。
>
> **14:17　小晴**　请把图 3 最后一步也放到会上。原来晚到的 20 手会被拒绝。今天两个版本同一份回放，只有 #781 最后留了 20。

临下班，小晴提出的修法有了别人的署名。测试来问她，要不要把缺陷从对方的 PR 转到她名下。

**[读完整的 23 条群聊 →](examples/narrative.zh-CN.md)**　[当事人怎么反击](examples/narrative.zh-CN.md#reply)　[主管如何查清](examples/narrative.zh-CN.md#lead)　[打开 Skill](skills/narrative-manipulation-detection/SKILL.zh-CN.md)

**[说了也没用，怎么办？](examples/countermoves.zh-CN.md)**　如果主管已经站队、同事抢先写了汇报、测试正要转单，分别看第一步失效后还能做什么。

在仓库根目录运行 `python examples/replay.py`，用[合成流水](examples/replay.py)对比原版本、优化分支和候选修法。无需额外依赖。

<a id="credit"></a>

## 02　权责与贡献复盘 ｜ 我的 PR 关了，里面那个最难的决定上线了

![技术负责人让小晴关掉原 PR，季度材料里她只剩协助压测](comics/02-credit.png)

> 「我知道你花了不少时间。但评委点开就是一个 Closed。你写方案设计，到时候我不好替你解释。」

原方案按订单号去重。你拿两笔部分退款证明它会吞掉第二笔，又写了一个进程崩溃后重试漏记的测试。评审采纳了你的设计，搭档在新框架下重写了实现，连熬三晚把老数据迁完。

到了绩效校准，组里只收已合并的 PR。**你最怕评委打开两个 diff，因为代码确实没几行一样。**

[看如何用一条评审记录写出经得住追问的自评 →](examples/credit.zh-CN.md)　[打开 Skill](skills/credit-and-blame-audit/SKILL.zh-CN.md)

<a id="start"></a>

## 快速开始

默认英文，中文提问默认用简体中文回复。安装时请复制整个技能目录，中文说明与英文入口共用同一技能名。

**在本仓库里**　用支持 [AGENTS.md](AGENTS.md) 的 AI 助手打开仓库，把上方案例里的试用材料发给它。

**单独安装**　将 [skills](skills/) 下想用的整个技能文件夹复制到宿主的技能目录。使用当前机器的 Codex 时可放在 `~/.codex/skills/`，保留文件夹名称和内部结构，重新开启会话。在支持技能点名的客户端，也可以直接输入以下任一条，再附上材料。

```text
$narrative-manipulation-detection 我指出同事的 bug，他却把我的解法说成自己的。帮我核对群聊，写一句能发回去的话。
$credit-and-blame-audit 我是技术负责人。原型没合并，设计被重写了，校准时该怎么记两个人的贡献？
```

**其他对话工具**　把对应 SKILL.md 正文作为指令粘贴，再单独提供脱敏材料。只发必要片段，保留先后顺序、角色和版本。能否读取图片或附件取决于客户端。

两篇漫画均为虚构场景，使用 AI 辅助绘制。技能本身没有联网或存储脚本，模型运行位置和会话留存由宿主决定。请先确认材料可在该环境使用。分析只用于协作复盘，不替代管理、HR 或法务判断，非法律意见。

[查看行为测试](evals/checks.zh-CN.md)
