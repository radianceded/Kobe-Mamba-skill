# Kobemambaskill

一个通用的 `/kobe` 抽象段子 Skill。

它不应该被锁死在 Codex 里。它应该像一个群聊精神污染源一样，到处都能跑：Codex、Claude Code、任意支持 `SKILL.md` 的 Agent、任何 LLM 聊天框、本地命令行、QQ / Discord / Telegram 机器人，甚至你手搓的破 Flask 接口。

你输入：

```text
/kobe 我不想写代码
```

它输出：

```text
你不是不想写代码，你是还没要到球。打开 IDE，那就是你的斯台普斯。
```

这不是自律工具。  
这不是学习搭子。  
这是把日常破事强行包装成第四节绝杀文学的轻量黑盒。

## 现在它通用了

这个仓库提供四种入口：

| 场景 | 用哪个文件 |
| --- | --- |
| Agent / Skill 系统 | `SKILL.md` |
| 任意 LLM 聊天框 | `PROMPT.md` |
| 本地命令行 | `scripts/kobe.py` |
| 机器人 / 后端集成 | `generate_kobe_meme()` |

没有平台绑架。没有数据库。没有 RAG。没有 multi-agent。没有用户画像。没有凌晨四点 PUA。

只有一句话被篮球化之后，像事故现场的战术板一样荒诞地贴在群聊里。

## 玩法

```text
/kobe 数据库炸了
```

```text
数据库没有炸，它只是选择了高难度后仰。慢查询日志，就是今晚的录像回放。
```

```text
/kobe 期末复习不完了
```

```text
前三节你在散步，第四节你想封神。可以，但先把目录当防守人过一遍。
```

```text
/kobe 电脑卡了
```

```text
不是电脑卡，是 CPU 正在被三人包夹。任务管理器一开，全场技术统计表。
```

## 方式一：作为通用 Agent Skill

很多 Agent Skill 都使用一个目录加 `SKILL.md` 的结构。这个仓库根目录就是一个可用 Skill。

通用安装思路：

```text
把本仓库复制/克隆到你的 Agent skills 目录，然后重启或刷新 Agent。
```

示例：

```powershell
git clone https://github.com/radianceded/Kobe-Mamba-skill.git Kobemambaskill
```

不同工具的 skills 目录不完全一样：

- Codex 用户级目录通常是：`~/.codex/skills/Kobemambaskill`
- Claude Code 用户级目录通常是：`~/.claude/skills/Kobemambaskill`
- 其他 Agent：找它的 custom skills / tools / instructions 目录，把整个仓库放进去

然后在聊天里输入：

```text
/kobe 今天上班像被包夹
```

## 方式二：任何 LLM 都能用

如果你的工具不支持 Skill 目录，直接打开 `PROMPT.md`，把里面的规则复制到系统提示词、角色设定、Bot Prompt、快捷指令里。

然后用户发：

```text
/kobe 接口 500 了
```

模型就按规则输出段子本体。

这就是最小黑盒：一个 Prompt，哪里都能塞，塞哪哪抽象。

## 方式三：本地命令行

需要 Python 3，无第三方依赖。

```powershell
python .\scripts\kobe.py "/kobe 电脑卡了"
```

macOS / Linux：

```bash
python3 scripts/kobe.py "/kobe 数据库炸了"
```

## 方式四：接进自己的机器人

直接调用函数：

```python
from scripts.kobe import generate_kobe_meme

reply = generate_kobe_meme("/kobe bug 改不完了")
print(reply)
```

你可以把它接到：

- QQ 机器人
- Discord Bot
- Telegram Bot
- 企业微信 / 飞书机器人
- Flask / FastAPI 小接口
- 任何能调用 Python 的脏活累活

## 测试

```powershell
python -m unittest discover -s .\tests
```

覆盖：

- 普通生活输入
- 技术输入
- 空输入
- 危险 / 违法 / 自残类输入的安全转向

## 安全边界

它可以缺德，但不负责越线。

- 不侮辱真实逝者本人
- 不描写或消费真实事故细节
- 不输出种族歧视
- 不对现实个人做人身攻击
- 不鼓励伤害自己或他人
- 遇到危险、违法、自残、仇恨内容，直接短拒绝或安全转向

群聊可以地狱一点，但别把现实灾难当素材。那不是曼巴，那是脑子最后一攻打铁。

## 仓库结构

```text
.
├── SKILL.md          # 通用 Agent Skill 入口
├── PROMPT.md         # 任意 LLM 可复制提示词
├── skill.json        # 轻量通用元数据
├── scripts/
│   └── kobe.py       # 无依赖本地生成器
└── tests/
    └── test_kobe.py  # 单元测试
```

## 一句话卖货

Kobemambaskill：  
把你的日常破事、代码爆炸、期末红温、电脑半死不活，全部剪成洛杉矶凌晨四点的抽象录像回放。

问题没解决，但群聊已经赢了。
