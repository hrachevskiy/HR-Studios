import engine, pages1, pages2, pages3, pages4
PAGES = pages1.P + pages2.P + pages3.P + pages4.P
by = {p["slug"]: p for p in PAGES}
sec = {}
for p in PAGES: sec.setdefault(p["section"], []).append(p)
NAV = [(s, [(p["slug"], p["title"], str(p.get("num", "•")) if p.get("num") else "•") for p in ps]) for s, ps in sec.items()]
engine.build(PAGES, NAV)
