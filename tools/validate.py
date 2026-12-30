import hashlib, json, pathlib, re
root = pathlib.Path(__file__).resolve().parents[1]
manifest = json.loads((root / "manifest.json").read_text())
assert manifest["schema"] == 1
ids, packs = set(), set()
for item in manifest["packs"]:
    key = (item["id"], item["version"])
    assert key not in packs and isinstance(item["version"], int) and item["version"] >= 1
    packs.add(key)
    assert re.fullmatch(r"packs/[A-Za-z0-9_-]+\.json", item["path"])
    data = (root / item["path"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == item["sha256"]
    for s in json.loads(data):
        assert re.fullmatch(r"[A-Za-z0-9_-]{1,80}", s["id"]) and s["id"] not in ids
        ids.add(s["id"])
        assert all(s[k].strip() for k in ("title", "genre", "text"))
        assert isinstance(s["minutes"], int) and s["minutes"] > 0
        assert set(s["quizzes"]) == {"1", "7", "30"}
        prompts = set()
        for qs in s["quizzes"].values():
            assert len(qs) == 3
            for q, typ, diff in zip(qs, ["choice", "choice", "typed"], ["easy", "medium", "hard"]):
                assert q["type"] == typ and q["difficulty"] == diff
                assert q["prompt"] not in prompts and all(q[k].strip() for k in ("prompt","hint","answer"))
                prompts.add(q["prompt"])
                if typ == "choice":
                    assert 2 <= len(q["choices"]) <= 6 and len(set(q["choices"])) == len(q["choices"]) and q["answer"] in q["choices"]
                else:
                    assert isinstance(q["exact"], bool) and q["answer"] in q["aliases"]
                    assert all(1 <= len(a.split()) <= 3 for a in q["aliases"])
print(f"Validated {len(packs)} packs, {len(ids)} stories")
