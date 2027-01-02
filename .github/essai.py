import json, pathlib, subprocess, sys
mode = sys.argv[1]
L = pathlib.Path("crates/rf-app/locales")
if mode != "none":
    subprocess.run([sys.executable, "scripts/i18n_source.py"], check=True, stdout=subprocess.DEVNULL)
    source = json.loads((L / "_source.json").read_text(encoding="utf-8"))
    for p in L.glob("*.json"):
        if not p.name.startswith("_"):
            have = json.loads(p.read_text(encoding="utf-8"))
            p.write_text(json.dumps({e["id"]: have.get(e["id"], e["en"]) for e in source}, ensure_ascii=False), encoding="utf-8")
    if mode == "no-french":
        (L / "fr-FR.json").unlink()
    if mode == "no-count":
        (L / "_source.json").write_text(json.dumps([e for e in source if e["key"] != "@files_one"], ensure_ascii=False), encoding="utf-8")
