import json,sys
from playwright.sync_api import sync_playwright
JS=open("tools/check-layout.js").read()
URL="http://localhost:8765/index.html"
LONG="Bartholomew Featherstonehaugh-Smith"
def setup(pg):
    pg.goto(URL); pg.wait_for_timeout(200); pg.evaluate("localStorage.clear()"); pg.reload(); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    pg.fill("#name",LONG); pg.fill("#oName",LONG); pg.fill("#meet","The Brier Creek Community Center parking lot")
    for _ in range(3): pg.click("#addMem")
    pg.fill("#h1n",LONG); pg.fill("#h2n","Sam"); pg.check("#h1c2")
    pg.click("#all")
    for _ in range(3): pg.click("#addBank")
    for t in ["#in2On","#llOn","#carOn","#watOn","#netOn","#vetOn"]: pg.check(t)
    pg.select_option("#inPick",label="UnitedHealthcare Medicare supplement"); pg.select_option("#in2Pick",label="Blue Cross NC Medicare Advantage")
    pg.select_option("#power","other")
    pg.evaluate("document.activeElement.blur()"); pg.wait_for_timeout(300)
widths=[int(a) for a in sys.argv[1:]] or [280,320,360,375,390,414,430,768,1024,1300]
with sync_playwright() as p:
    b=p.chromium.launch(); bad=0
    for w in widths:
        for sch in ["light","dark"]:
            ctx=b.new_context(viewport={"width":w,"height":900},color_scheme=sch,has_touch=w<1000,is_mobile=w<1000)
            pg=ctx.new_page(); setup(pg)
            fam=pg.evaluate("document.fonts.check('18px Inter')")
            r=pg.evaluate(JS); n=sum(len(v) for v in r.values()); bad+=n
            print(f"{w}px {sch} (Inter loaded: {fam}): {n} problems" + ("" if not n else "\n  "+"\n  ".join(f"{k}: {x}" for k,v in r.items() for x in v[:12])))
            if w in (320,390) and sch=="light":
                pg.evaluate("window.scrollTo(0,document.getElementById('accList').getBoundingClientRect().top+scrollY-60)"); pg.wait_for_timeout(150); pg.screenshot(path=f"/tmp/ov-{w}-banks.png")
                pg.evaluate("window.scrollTo(0,document.getElementById('members').getBoundingClientRect().top+scrollY-60)"); pg.wait_for_timeout(150); pg.screenshot(path=f"/tmp/ov-{w}-mem.png")
            ctx.close()
    b.close(); print("TOTAL",bad)
