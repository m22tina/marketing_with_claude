/* =====================================================================
   Landing page blocks · CORE JS v1.0
   Gives blocks 3 things, so they never need to know about each other:
   1. LP.config  – page settings from page.json / brand.json (leadUrl, whatsapp, phone)
   2. LP.track() – one dataLayer wrapper (works with Google Tag Manager)
   3. The lead contract:
        any element with  data-lp-lead  [data-option="…"] [data-mode="…"]
        → if a lead-form component is on the page: fires  lp:lead  and scrolls to it
          (the form pre-fills itself from the event)
        → if not: goes to LP.config.leadUrl?option=…&mode=…  so the same button works
          on any page of the site
   Any element with data-lp-cta="name" is tracked as lp_cta_click {cta, section, option}.
   ===================================================================== */
(function(){
  var LP=window.LP=window.LP||{};
  LP.config=Object.assign({leadUrl:'/contact/',whatsapp:'',phone:''},LP.config||{});
  LP.track=function(event,data){(window.dataLayer=window.dataLayer||[]).push(Object.assign({event:event},data||{}));};
  LP.lead=function(detail){
    detail=detail||{};
    var form=document.querySelector('[data-lp-component^="lead-form"]');
    if(form){document.dispatchEvent(new CustomEvent('lp:lead',{detail:detail}));form.scrollIntoView({behavior:'smooth',block:'start'});return;}
    var q=new URLSearchParams();Object.keys(detail).forEach(function(k){if(detail[k])q.set(k,detail[k]);});
    location.href=LP.config.leadUrl+(q.toString()?'?'+q:'');
  };
  document.addEventListener('click',function(e){
    var t=e.target.closest('[data-lp-cta]');
    if(t){var s=t.closest('[data-lp-section]');LP.track('lp_cta_click',{cta:t.getAttribute('data-lp-cta'),section:s?s.getAttribute('data-lp-section'):null,option:t.getAttribute('data-option')||null});}
    var b=e.target.closest('[data-lp-lead]');
    if(!b)return;
    e.preventDefault();
    LP.lead({option:b.getAttribute('data-option')||'',mode:b.getAttribute('data-mode')||''});
  });
  /* Contact links filled from config so numbers live in one place; hidden when not set */
  document.addEventListener('DOMContentLoaded',function(){
    document.querySelectorAll('[data-lp-brand-name]').forEach(function(e){if(LP.config.brandName)e.textContent='© '+new Date().getFullYear()+' '+LP.config.brandName;});
    document.querySelectorAll('[data-lp-wa]').forEach(function(a){if(LP.config.whatsapp)a.href=LP.config.whatsapp;else a.hidden=true;});
    document.querySelectorAll('[data-lp-tel]').forEach(function(a){if(LP.config.phone){a.href='tel:'+LP.config.phone;if(a.hasAttribute('data-lp-tel-text'))a.textContent=LP.config.phone;}else a.hidden=true;});
  });
})();
