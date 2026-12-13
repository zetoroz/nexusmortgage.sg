/* Nexus Mortgage site chrome: mobile menu and WhatsApp bubble. */
(function(){
  var m=document.getElementById('nx-menu'),o=document.getElementById('nx-open'),c=document.getElementById('nx-close');
  function set(open){if(!m)return;m.classList.toggle('open',open);if(o)o.setAttribute('aria-expanded',String(open));document.documentElement.style.overflow=open?'hidden':'';if(open&&c)c.focus();else if(o)o.focus();}
  if(o)o.addEventListener('click',function(){set(true)});
  if(c)c.addEventListener('click',function(){set(false)});
  if(m)m.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){set(false)})});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m&&m.classList.contains('open'))set(false)});
  var p=location.pathname.replace(/index\.html$/,'');
  document.querySelectorAll('.nx-links a').forEach(function(a){var h=a.getAttribute('href');if(h!=='/'&&p.indexOf(h)===0)a.setAttribute('aria-current','page')});
  var wa=document.getElementById('wa-float'),f=document.getElementById('nx-footer');
  if(wa&&f&&'IntersectionObserver' in window){new IntersectionObserver(function(es){wa.classList.toggle('away',es[0].isIntersecting)},{threshold:0.05}).observe(f);}
})();
