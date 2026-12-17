# Fill every field with long real-world values, then check every printed row in every mode:
# a phone number must never be cut; report rows where a name got shortened with "..."
from playwright.sync_api import sync_playwright
LONG="Christopher Montgomery-Schomburg"
CHECK="""()=>{const out={clipped:[],shortened:[]};
 document.querySelectorAll('#pages .hr, #pages .wr').forEach(r=>{const rr=r.getBoundingClientRect();
  const b=r.querySelector('b'), l=r.querySelector('.l');
  if(b){const br=b.getBoundingClientRect(); if(br.right>rr.right+0.5||br.left<rr.left-0.5||b.scrollWidth>b.clientWidth+1) out.clipped.push(r.textContent.trim().slice(0,60))}
  if(l&&l.scrollWidth>l.clientWidth+1) out.shortened.push(r.textContent.trim().slice(0,70))});
 return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1300,"height":900})
    pg.goto("http://localhost:8765/index.html"); pg.wait_for_timeout(600)
    pg.fill("#name","Nathan Schomburg"); pg.fill("#myPhone","9109646292")
    pg.fill("#oName","Rick Schomburg"); pg.fill("#oPhone","6142700810"); pg.fill("#lName",LONG); pg.fill("#lPhone","9195550000")
    pg.fill("#meet","Harris Teeter parking lot on Leesville Rd"); pg.fill("#meet2","Mom's house across town in North Raleigh")
    pg.click("#all")
    for i in range(10): pg.check(f"#acc-{i}")
    pg.select_option("#power",index=1); pg.fill("#phN","CVS Pharmacy on Leesville Church Road"); pg.fill("#phP","9195551111")
    pg.fill("#drN","Dr. Amit Sharma, Satyam Primary Care"); pg.fill("#drP","9195552222")
    pg.select_option("#inPick",label="UnitedHealthcare") if pg.locator("#inPick option:text-is('UnitedHealthcare')").count() else pg.select_option("#inPick",index=8)
    for t in ["in2On","llOn","cellOn","carOn","rsaOn","watOn","netOn","vetOn"]: pg.check("#"+t)
    for f,v in [("in2N","AARP Medicare Supplement Plan G"),("llN","Greystar Property Management"),("carN","State Farm Mutual Automobile"),("watN","City of Raleigh Public Utilities"),("netN","AT&T Internet"),("vetN","Leesville Animal Hospital")]:
        pg.fill("#"+f,v); pg.fill("#"+f[:-1]+"P","8005551234")
    pg.select_option("#cellPick",label="Consumer Cellular"); pg.select_option("#rsaPick",label="Allstate Roadside")
    pg.fill("#meds","Lisinopril 10mg, atorvastatin 20mg, metformin 500mg"); pg.fill("#allg","Penicillin, sulfa drugs, shellfish")
    for mode in ["#hhF","#hhR"]:
        pg.check(mode); pg.click("#addMem") if pg.is_visible("#addMem") and not pg.is_visible("#m1") else None
        pg.fill("#h1n",LONG); pg.fill("#h1p","9198808709"); pg.check("#h1c1")
        pg.wait_for_timeout(300)
        r=pg.evaluate(CHECK); print(mode,"phones cut off:",r["clipped"]); print("  names shortened:",r["shortened"])
        for i in range(pg.locator("#pages .pg").count()): pg.locator("#pages .pg").nth(i).screenshot(path=f"/tmp/f{mode[3]}{i}.png")
