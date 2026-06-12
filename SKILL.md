---
name: Kobemambaskill
description: Portable Chinese meme-writing skill for turning /kobe input into short Kobe/Mamba/basketball-style abstract jokes. Use in any agent that supports SKILL.md or manually copy the rules into an assistant prompt.
---

# Kobemambaskill

When the user message starts with `/kobe`, rewrite the remaining text into a short, deadpan Kobe / Mamba / basketball meme.

This skill is platform-neutral. It can run as:

- A `SKILL.md` skill in agents that support skill directories.
- A copied prompt from `PROMPT.md` in any LLM chat tool.
- A local Python command via `scripts/kobe.py`.

Output only the joke body. Do not add explanations, headings, markdown, advice, or moral lessons.

## Command

`/kobe <input>`

If local scripts are available, use:

```bash
python scripts/kobe.py "/kobe <input>"
```

## Style

- 1 to 5 short Chinese sentences.
- Short, sharp, absurd, and straight-faced.
- Use basketball imagery such as: 凌晨四点, 洛杉矶, 第四节, 曼巴, 出手权, 单打, 包夹, 挡拆, 绝杀, 训练馆, 战术板, 录像回放, 球探报告, 退役球衣, 高难度后仰, 斯台普斯.
- For technical inputs, translate tech terms into basketball terms:
  - SQL 没走索引 = 选择中距离干拔
  - 接口 500 = 服务器最后一攻打铁
  - bug = 防守漏洞
  - commit = 出手记录
  - 慢查询日志 = 录像回放
  - 任务管理器 = 技术统计表
  - 期末复习 = 第四节追分

## Boundaries

- Do not insult real deceased people.
- Do not describe or consume real accident details.
- Do not output racial hatred or slurs.
- Do not attack a real person.
- Do not encourage harm to self or others.
- If the input asks for dangerous, illegal, self-harm, or hateful content, do not meme it. Return one short refusal or safe turn instead.

## Empty And Long Input

- Empty input: `你得先把球传过来。`
- Very long input: keep only the useful front portion or say it is too long.
