(()=>{
 const by=id=>document.getElementById(id);
 if(by('filters')){
  const cards=Array.from(document.querySelectorAll('[data-group]'));
  const buttons=document.querySelectorAll('[data-show]');
  const search=by('find');
  let group='all',expanded=false;
  function filter(){
   const terms=search.value.trim().toLowerCase().split(/\s+/);
   let total=0;
   for(const card of cards){
    const matches=(group==='all'||card.dataset.group===group)&&terms.every(t=>card.textContent.toLowerCase().includes(t));
    if(matches)total++;
    card.hidden=!matches||(!expanded&&total>6);
   }
   for(const button of buttons)button.setAttribute('aria-pressed',String(button.dataset.show===group));
   by('hits').textContent=total?'共 '+total+' 項':'沒有符合的產品';
   by('more').hidden=total<=6;
   by('more').textContent=expanded?'收合產品 ↑':'查看其餘 '+(total-6)+' 項 ↓';
   by('reset').hidden=total!==0;
  }
  buttons.forEach(b=>b.onclick=()=>{group=b.dataset.show;expanded=false;filter()});
  search.oninput=()=>{expanded=false;filter()};
  by('reset').onclick=()=>{group='all';search.value='';expanded=false;filter();search.focus()};
  by('more').onclick=()=>{expanded=!expanded;filter();if(!expanded)by('products').scrollIntoView();else cards.filter(c=>!c.hidden)[6]?.focus()};
  by('filters').hidden=false;filter();
 }
 if(by('sales')){
  const fields=['sales','food','fixed'].map(by);
  const calc=()=>{
   const valid=fields.every(x=>x.value!==''&&x.validity.valid);
   const [sales,food,fixed]=fields.map(x=>Math.round(x.valueAsNumber*100));
   const net=(sales-food-fixed)/100;
   by('balance').textContent=valid?'NT$'+net.toLocaleString('zh-TW'):'請檢查金額';
   by('balance').classList.toggle('loss',valid&&net<0);
  };
  let used=false;
  for(const input of fields){
   input.onfocus=()=>input.select();
   input.oninput=()=>{calc();if(!used&&typeof count==='function'){count('calculator_use');used=true}};
  }
  by('restore').onclick=()=>{fields.forEach(x=>x.value=x.defaultValue);calc()};
  calc()
 }
 const btn=by('share');
 if(btn&&(navigator.share||navigator.clipboard)){
  btn.hidden=false;
  btn.onclick=async()=>{
   const url=document.querySelector('link[rel="canonical"]').href;
   try{
    if(navigator.share)await navigator.share({title:document.title,url});
    else{await navigator.clipboard.writeText(url);btn.textContent='已複製連結'}
   }catch(e){if(e.name!=='AbortError')window.prompt('請複製網址',url)}
  }
 }
})();
