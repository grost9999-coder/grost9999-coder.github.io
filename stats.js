// Optional public GA4 measurement ID. No external script is loaded without opt-in.
const measurementId = '';
const key='hanben.stats.v1';
const configured=/^G-[A-Z0-9]+$/.test(measurementId);
const el=id=>document.getElementById(id);
function read(){try{return JSON.parse(localStorage.getItem(key))||{}}catch{return {}}}
function save(value){try{localStorage.setItem(key,JSON.stringify(value));return true}catch{return false}}
const path=location.pathname;
const tagged=new URLSearchParams(location.search).get('utm_source')||'';
let host='';
try{host=new URL(document.referrer).hostname}catch{}
let source=host===location.hostname?'站內':/^(chatgpt|google|line|facebook|bing|gemini|perplexity)(\.com)?$/i.test(tagged)?tagged.toLowerCase():host.match(/(?:^|\.)(google|chatgpt|bing|perplexity|facebook|line)\./i)?.[1]||(host?'其他轉介':'直接或未知');
const state=read();
try{
 if(source==='站內')source=sessionStorage.getItem('hanben.source')||source;
 else if(!state.off)sessionStorage.setItem('hanben.source',source);
}catch{}

const online=configured&&state.cloud===true&&!state.off;
if(online){
 window.dataLayer=window.dataLayer||[];
 window.gtag=function(){window.dataLayer.push(arguments)};
 gtag('js',new Date());
 gtag('config',measurementId,{send_page_view:false,page_location:location.origin+path,page_referrer:host?'https://'+host+'/':'',allow_google_signals:false,allow_ad_personalization_signals:false});
 const script=document.createElement('script');
 script.async=true;script.src='https://www.googletagmanager.com/gtag/js?id='+measurementId;
 document.head.append(script)
}
function count(event){
 const s=read();if(s.off)return;
 s.totals=s.totals||{};
 const k=[event,path,source].join(' | ');
 s.totals[k]=(s.totals[k]||0)+1;
 save(s);
 if(online)gtag('event',event,{page_path:path,entry_source:source});
}
if(path!='/stats/')count('page_view');
document.addEventListener('click',e=>{
 const a=e.target.closest('a');if(!a)return;
 if(a.hostname==='apps.apple.com')count('app_store_click');
 else if(a.pathname==='/stall/')count('product_click');
});
let used=false;
document.querySelector('form')?.addEventListener('input',()=>{if(!used){count('calculator_use');used=true}});
if(el('totals')){
 const names={page_view:'瀏覽',product_click:'查看記帳王',app_store_click:'前往商店',calculator_use:'使用試算'};
 el('totals').textContent=Object.entries(state.totals||{}).map(([k,v])=>{
 const [event,page,from]=k.split(' | ');return (names[event]||event)+'　'+page+'　'+from+'　× '+v}).join('\n')||'此瀏覽器尚無紀錄。';
 el('toggle').textContent=state.off?'啟用本機紀錄':'暫停本機紀錄';
 el('toggle').onclick=()=>{save({...state,off:!state.off,cloud:false});location.reload()};
 el('clear').onclick=()=>{save({...state,totals:{}});location.reload()};
 if(configured){
 el('cloud').hidden=false;el('cloud').textContent=online?'停止傳送至 GA4':'同意傳送至 GA4';
 el('cloud').onclick=()=>{save({...state,off:false,cloud:!online});location.reload()};
 el('notice').textContent=online?'已同意傳送至 Google Analytics。':'經你同意後，本站會載入 Google Analytics 並傳送頁面、來源與點擊事件，可能使用 Cookie。';
 }
}
if(el('filters')){
 el('filters').hidden=false;
 el('filters').onclick=e=>{
  const group=e.target.dataset.show;if(!group)return;
  document.querySelectorAll('[data-show]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.show===group)));
  document.querySelectorAll('[data-group]').forEach(a=>a.hidden=group!=='all'&&a.dataset.group!==group);
 };
}
