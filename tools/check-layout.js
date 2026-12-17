() => {
  const out={overlap:[],spill:[],wide:[]};
  const vw=document.documentElement.clientWidth;
  const skip=n=>n.closest('#pages,#printSheet,.sr,[hidden],script,style');
  const items=[];
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  let n; while((n=w.nextNode())){
    if(!n.textContent.trim())continue;
    const el=n.parentElement; if(!el||skip(el))continue;
    const cs=getComputedStyle(el); if(cs.visibility==='hidden'||cs.display==='none')continue;
    const r=document.createRange(); r.selectNodeContents(n);
    const rects=[...r.getClientRects()].filter(x=>x.width>0.5&&x.height>0.5);
    if(!rects.length)continue;
    items.push({el,txt:n.textContent.trim().slice(0,30),rects});
  }
  const name=e=>(e.id?'#'+e.id:e.tagName.toLowerCase()+(e.className&&typeof e.className==='string'?'.'+e.className.split(' ')[0]:''));
  // text over text
  for(let i=0;i<items.length;i++)for(let j=i+1;j<items.length;j++){
    for(const a of items[i].rects)for(const b of items[j].rects){
      const x=Math.min(a.right,b.right)-Math.max(a.left,b.left), y=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
      const ci=!!items[i].el.closest('.chd'),cj=!!items[j].el.closest('.chd');
      // fixed bars float over the page on purpose: only check the top bar's own text against itself
      if(x>2&&y>3&&!(items[i].el.closest('.bar')||items[j].el.closest('.bar'))&&ci===cj){out.overlap.push(`"${items[i].txt}" (${name(items[i].el)}) over "${items[j].txt}" (${name(items[j].el)})`);break}
    }
  }
  // text spilling out of the nearest box-like ancestor, or off screen
  for(const it of items){
    let box=it.el; while(box&&getComputedStyle(box).display==='inline')box=box.parentElement;
    const br=box.getBoundingClientRect();
    for(const r of it.rects){
      if(r.right>br.right+1.5||r.left<br.left-1.5){out.spill.push(`"${it.txt}" spills out of ${name(box)} by ${Math.round(Math.max(r.right-br.right,br.left-r.left))}px`);break}
      if(r.right>vw+1){out.wide.push(`"${it.txt}" goes off screen`);break}
    }
  }
  if(document.documentElement.scrollWidth>vw+1)out.wide.push('page scrolls sideways: '+document.documentElement.scrollWidth+' > '+vw);
  for(const k in out)out[k]=[...new Set(out[k])];
  return out;
}
