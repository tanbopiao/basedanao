"""贝大脑核心算子：只读同步与增值分离。"""
from __future__ import annotations
from typing import Any, Dict


def sync(local: Dict[str, str], remote: Dict[str, str]) -> Dict[str, Any]:
    """比对本地快照与远端清单，输出增量。只读：不修改任何一侧。

    返回 added / updated / unchanged 三类，updated 附新旧值。
    """
    added = {k: v for k, v in remote.items() if k not in local}
    updated = {k: {"old": local[k], "new": v} for k, v in remote.items()
               if k in local and local[k] != v}
    unchanged = sorted(k for k in remote if k in local and local[k] == remote[k])
    return {"added": added, "updated": updated, "unchanged": unchanged}


def promote(increments: Dict[str, Any], hub: Dict[str, Any]) -> Dict[str, Any]:
    """增值入中枢：added 与 updated 写入中枢副本，原典（remote）不动。"""
    hub = dict(hub)
    applied = []
    for k, v in increments["added"].items():
        hub[k] = v; applied.append(k)
    for k, chg in increments["updated"].items():
        hub[k] = chg["new"]; applied.append(k)
    return {"hub": hub, "applied": applied}

DISPATCH = {"sync": sync, "promote": promote}
TOOLS_META = {
  "sync": {"desc": "贝大脑增量比对（只读）", "schema": {"type": "object", "properties": {"local": {"type": "object"}, "remote": {"type": "object"}}, "required": ["local", "remote"]}},
  "promote": {"desc": "增值入中枢（原典不动）", "schema": {"type": "object", "properties": {"increments": {"type": "object"}, "hub": {"type": "object"}}, "required": ["increments", "hub"]}},
}
