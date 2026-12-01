const WA_NUMBER='919179679502';
const waLink=m=>`https://wa.me/${WA_NUMBER}?text=${encodeURIComponent(m)}`;
const burger=document.querySelector('.burger'),menu=document.querySelector('.nav ul');
burger.onclick=()=>{const o=menu.classList.toggle('open');burger.setAttribute('aria-expanded',o)};
document.querySelectorAll('[data-wa]').forEach(a=>{
  const m=a.dataset.wa||`Hi Glowcraft Studio, I'm on your "${document.title.split('|')[0].trim()}" page and would like more information.`;
  a.href=waLink(m);a.target='_blank';a.rel='noopener';
});
document.querySelectorAll('form[data-wa-form]').forEach(f=>f.addEventListener('submit',e=>{
  e.preventDefault();
  let t=f.dataset.waForm+'\n';
  new FormData(f).forEach((v,k)=>{if(v)t+=`${k}: ${v}\n`});
  window.open(waLink(t.trim()),'_blank');
}));
// Gallery: filters + lightbox
(()=>{
  const figs=[...document.querySelectorAll('.gal figure')];if(!figs.length)return;
  document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{
    document.querySelectorAll('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));
    figs.forEach(f=>f.hidden=!(b.dataset.f==='all'||f.dataset.c===b.dataset.f));
  });
  const lb=document.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-label','Image viewer');
  lb.innerHTML='<button type="button">Close</button><img alt=""><p></p>';document.body.appendChild(lb);
  const img=lb.querySelector('img'),cap=lb.querySelector('p');
  const open=f=>{const i=f.querySelector('img');img.src=i.src;img.alt=i.alt;cap.textContent=i.alt;lb.classList.add('on');lb.querySelector('button').focus()};
  const close=()=>lb.classList.remove('on');
  figs.forEach(f=>{f.tabIndex=0;f.onclick=()=>open(f);f.onkeydown=e=>{if(e.key==='Enter')open(f)}});
  lb.onclick=close;document.addEventListener('keydown',e=>e.key==='Escape'&&close());
})();
