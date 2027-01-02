document.querySelectorAll('[data-in]').forEach(el=>{
  const a=[];const fx=el.dataset.fx||'hyn';const dur=fx==='glitch'?'.7s':fx==='vula'?'.45s':'.55s';
  a.push(`${fx} ${dur} cubic-bezier(.2,.8,.2,1) ${el.dataset.in}s both`);
  if(el.dataset.out)a.push(`del .35s ease-in ${el.dataset.out}s forwards`);
  if(el.dataset.shake)el.dataset.shake.split(',').forEach(t=>a.push(`dridhje .35s linear ${t}s`));
  el.style.animation=a.join(',');el.style.opacity='';
});
