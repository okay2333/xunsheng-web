#!/usr/bin/env python3
"""把 data/ 下的数据注入模板，生成可直接打开 / 部署的 index.html。

用法： python3 build.py
"""
import json, pathlib

root = pathlib.Path(__file__).parent
tpl = (root / "index.template.html").read_text(encoding="utf-8")
nce = json.loads((root / "data/nce2.json").read_text(encoding="utf-8"))
vocab = json.loads((root / "data/words.json").read_text(encoding="utf-8"))
books = json.loads((root / "data/books.json").read_text(encoding="utf-8"))

dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
out = (tpl.replace("__NCE_DATA__", dump(nce))
          .replace("__VOCAB_DATA__", dump(vocab))
          .replace("__BOOKS_DATA__", dump(books)))
(root / "index.html").write_text(out, encoding="utf-8")
print(f"index.html 已生成：{len(out.encode())/1024:.0f} KB")
