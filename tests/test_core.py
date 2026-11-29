import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from basedanao.core import sync, promote


def test_sync_classifies():
    r = sync({"a": "1", "b": "2"}, {"a": "1", "b": "3", "c": "4"})
    assert r["added"] == {"c": "4"}
    assert r["updated"] == {"b": {"old": "2", "new": "3"}}
    assert r["unchanged"] == ["a"]


def test_promote_never_touches_source():
    remote = {"a": "1"}
    inc = {"added": {"b": "2"}, "updated": {}}
    hub, applied = promote(inc, {})["hub"], promote(inc, {})["applied"]
    assert remote == {"a": "1"}          # 原典不动
    assert hub == {"b": "2"} and applied == ["b"]
