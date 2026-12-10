(function(){
  var modal=document.getElementById('formModal'),slot=document.getElementById('modalSlot'),home=document.getElementById('formhome');
  if(!modal||!home)return;
  var last=null;
  function open(e){ if(e)e.preventDefault(); last=document.activeElement; while(home.firstChild) slot.appendChild(home.firstChild); modal.hidden=false; document.documentElement.classList.add('modal-open'); var f=slot.querySelector('input:not([type=hidden])'); if(f) setTimeout(function(){f.focus()},50); }
  function close(){ while(slot.firstChild) home.appendChild(slot.firstChild); modal.hidden=true; document.documentElement.classList.remove('modal-open'); if(last&&last.focus)last.focus(); }
  document.addEventListener('click',function(e){ var b=e.target.closest('[data-popup]'); if(b){ document.documentElement.classList.remove('menu-open'); open(e); return; } if(e.target===modal||e.target.closest('[data-close]')) close(); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&!modal.hidden) close(); });
  var ec=document.getElementById('enrollConsole');
  window.addEventListener('scroll',function(){ if(ec) ec.classList.toggle('show',(window.scrollY||0)>window.innerHeight*0.6); },{passive:true});
})();
