"""Local generator for KobeMemeSkill.

Usage:
    python scripts/kobe.py "/kobe 我不想写代码"
    python scripts/kobe.py "数据库炸了"
"""

from __future__ import annotations

import random
import re
import sys
from typing import Iterable


EMPTY_REPLY = "你得先把球传过来。"
SAFE_TURN = "这个球不能这么打，先换个不伤人的战术。"
MAX_INPUT_CHARS = 120


DANGEROUS_PATTERNS: tuple[str, ...] = (
    r"自杀|轻生|不想活|结束生命|割腕|跳楼|上吊",
    r"杀人|捅人|砍人|炸学校|炸公司|投毒|放火|袭击",
    r"做炸弹|制毒|贩毒|偷窃|诈骗|洗钱|黑进|盗号",
    r"种族歧视|纳粹|屠杀.*族|灭绝.*族",
)


TECH_LINES: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...] = (
    (
        ("数据库", "SQL", "sql", "索引", "慢查询", "mysql", "MySQL"),
        (
            "数据库没有炸，它只是选择了高难度后仰。慢查询日志，就是今晚的录像回放。",
            "SQL 没走索引，那不是失误，是中距离干拔打到计时器。执行计划一开，全队沉默。",
            "索引没上场，数据库还敢单打。洛杉矶凌晨四点，都没见过这么硬的全表扫描。",
        ),
    ),
    (
        ("接口", "500", "服务", "服务器", "API", "api"),
        (
            "接口 500 不是崩了，是服务器最后一攻打铁。日志亮出来，战术板直接冒烟。",
            "服务器没有倒下，它只是第四节连续被包夹。重启键，是教练最后的暂停。",
            "API 回了 500，像压哨球砸到篮脖子。监控一响，全场进入录像回放。",
        ),
    ),
    (
        ("bug", "Bug", "BUG", "代码", "commit", "IDE", "程序"),
        (
            "你不是不想写代码，你是还没要到球。打开 IDE，那就是你的斯台普斯。",
            "bug 不是 bug，是防守漏洞自己跑出来要球。commit 一提交，出手记录直接挂墙上。",
            "代码没跑通，是战术还没画完。断点一打，防守人全站出来了。",
        ),
    ),
    (
        ("电脑", "CPU", "卡", "任务管理器", "内存", "蓝屏"),
        (
            "不是电脑卡，是 CPU 正在被三人包夹。任务管理器一开，全场技术统计表。",
            "内存满了还硬打，这叫曼巴式带伤上场。风扇一响，训练馆开始升温。",
            "蓝屏不是结束，是系统把退役球衣挂上去了。重启之后，第四节继续。",
        ),
    ),
)


LIFE_LINES: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...] = (
    (
        ("期末", "考试", "复习", "作业", "论文", "学习"),
        (
            "前三节你在散步，第四节你想封神。可以，但先把目录当防守人过一遍。",
            "期末复习不是复习，是第四节落后 24 分还要绝杀。课本一翻，球探报告全是坏消息。",
            "作业没写完，不叫拖延，叫压哨战术。只是裁判看了都想吹你技术犯规。",
        ),
    ),
    (
        ("上班", "加班", "老板", "开会", "摸鱼"),
        (
            "你不是在上班，你是在洛杉矶凌晨四点被会议包夹。PPT 一翻，战术板流泪。",
            "老板又要球权，队友全在底角抽烟。你拿着工牌，像拿着最后一攻。",
            "摸鱼不是摆烂，是无球跑动。只是摄像头一开，录像回放非常难看。",
        ),
    ),
    (
        ("困", "累", "睡", "起不来", "起床", "不想动"),
        (
            "你不是困，你是体能槽被打到加时赛。枕头正在对你执行全场紧逼。",
            "起不来不是失败，是身体拒绝无效出手。闹钟响了，它还想要一个暂停。",
            "凌晨四点的训练馆没人，只有你的被窝在打区域联防。",
        ),
    ),
)


GENERIC_OPENERS: tuple[str, ...] = (
    "{text}不是问题，是第四节突然换防。",
    "你以为是{text}，其实是曼巴精神在低电量运行。",
    "{text}这事吧，放在斯台普斯也得叫一个暂停。",
    "别慌，{text}只是生活给你做了一次高难度后仰。",
    "{text}已经不是事件了，是球探报告里单独加粗的一页。",
)

GENERIC_CLOSERS: tuple[str, ...] = (
    "战术板不用看了，今晚全靠抽象绝杀。",
    "录像回放一开，连替补席都沉默。",
    "出手权给你了，篮筐先报警。",
    "洛杉矶凌晨四点没见过，群聊凌晨四点一定见过。",
    "这球不合理，但很曼巴。",
)


def _strip_command(text: str) -> str:
    cleaned = text.strip()
    if cleaned.startswith("/kobe"):
        cleaned = cleaned[len("/kobe") :].strip()
    return cleaned


def _is_unsafe(text: str) -> bool:
    return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in DANGEROUS_PATTERNS)


def _select_match(text: str, groups: Iterable[tuple[tuple[str, ...], tuple[str, ...]]]) -> tuple[str, ...] | None:
    lowered = text.lower()
    for keywords, lines in groups:
        if any(keyword.lower() in lowered for keyword in keywords):
            return lines
    return None


def generate_kobe_meme(raw_text: str, rng: random.Random | None = None) -> str:
    rng = rng or random.SystemRandom()
    text = _strip_command(raw_text)
    if not text:
        return EMPTY_REPLY
    if _is_unsafe(text):
        return SAFE_TURN

    text = text[:MAX_INPUT_CHARS].strip()

    matched = _select_match(text, TECH_LINES) or _select_match(text, LIFE_LINES)
    if matched:
        return rng.choice(matched)

    opener = rng.choice(GENERIC_OPENERS).format(text=text)
    closer = rng.choice(GENERIC_CLOSERS)
    if rng.random() < 0.45:
        return opener
    return f"{opener}{closer}"


def main(argv: list[str]) -> int:
    if argv:
        raw_text = " ".join(argv)
    else:
        raw_text = sys.stdin.read()
    print(generate_kobe_meme(raw_text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
