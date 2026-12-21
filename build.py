import json,html
from pathlib import Path
from xml.etree import ElementTree as ET
root='https://grost9999-coder.github.io/'
products=json.loads(Path('products.json').read_text())
urls=[]
def save(path,title,desc,body,data):
    assert root+path not in urls
    schema={'@context':'https://schema.org','@graph':[dict(data,url=root+path)]}
    if not path:
        schema['@graph'].append({'@type':'WebSite','name':'瀚本數位','url':root})
    if path=='stall/':
        schema['@graph'].append({'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faq]})
    if data.get('@type')=='Article':
        data['headline']=title.split('｜')[0]
        schema['@graph'][0].update(headline=data['headline'],author={'@type':'Organization','name':'瀚本數位'},inLanguage='zh-Hant-TW')
    noindex='<meta name="robots" content="noindex">' if path=='stats/' else ''
    url=root+path
    if not noindex: urls.append(url)
    file=Path(path+'index.html')
    file.parent.mkdir(exist_ok=True,parents=True)
    verification = '<meta name="google-site-verification" content="-nCG8fB32aEEOzS6vygSkTjeMiigs0hhacrvQPxgpZ0" />\n' if not path else ''
    file.write_text(f'''<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{verification}<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="{root}market.svg">
<link rel="stylesheet" href="/style.css"><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False).replace('<',r'__LT__')}</script>{noindex}<script defer src="/stats.js"></script></head>
<body><header><a href="/"><b>瀚本數位</b></a><nav><a href="/#products">產品</a><a href="/guides/">教學</a><a href="/profit/">試算</a></nav></header>
<main>{body}</main><footer>瀚本數位<a href="/stats/">流量與隱私</a><a href="/#products">瀏覽產品 ↑</a></footer></body></html>'''.replace('__LT__',chr(92)+'u003c'))
guide='<a class="guide" href="/profit/"><small>免費工具　／　收攤試算</small><h3>擺攤一天賣一萬元，能留下多少？ ↗</h3>輸入營收、耗用成本、攤租與其他費用，立即試算。</a>'
cards=''
items=[]

guides=json.loads(Path('guides.json').read_text())
store=products[0]['store']
assert products[0]['slug']=='stall' and products[0]['status']=='已上架'
cta_store=f'<a class="btn" href="{html.escape(store)}">前往 App Store 下載 ↗</a>'
reads=''
for slug,title,desc,*parts in guides:
    reads+=f'<a class="read" href="/guides/{slug}/"><strong>{title} ↗</strong><span>{desc}</span></a>'
    content=''.join(f'<h2>{heading}</h2><p>{text}</p>' for heading,text in parts)
    save('guides/'+slug+'/',title+'｜瀚本數位',desc,f'<article class="article"><small><a href="/guides/">擺攤記帳教學</a>　／　範例試算</small><h1>{title}</h1><p>{desc}</p>{content}{guide}<h2>把每天的數字記下來</h2><p><a href="/stall/">查看攤商記帳王 PRO 功能與訂閱費用</a></p>{cta_store}</article>',{'@type':'Article','description':desc})
save('guides/','夜市與市集擺攤記帳教學｜瀚本數位','從收攤對帳、進貨耗用到比較市集攤租，三個例子教你算清楚擺攤損益。',f'<article class="article"><small>攤商實用指南</small><h1>擺攤記帳教學</h1>{reads}{guide}</article>',{'@type':'CollectionPage','name':'擺攤記帳教學'})
faq=[
('哪些裝置可以使用？','支援 iOS 17 以上的 iPhone、iPadOS 17 以上的 iPad。Mac 需使用 Apple M1 或更新晶片及 macOS 14 以上版本。'),
('PRO 訂閱費用是多少？','台灣月繳 NT$99、年繳 NT$1,089。符合資格的新訂閱者可試用一個月，期滿自動續訂。若不續訂，請至少在當期結束前 24 小時取消。以 App Store 確認畫面為準。'),
('可以分開記不同市集嗎？','可以。為各攤建立獨立帳本，切換帳本後再輸入當天的銷售和支出。'),
('換手機如何保留帳本？','本機帳本不會自動同步。換機或刪除 App 前請先匯出 JSON 備份，妥善保存後在新裝置匯入。恢復訂閱不會找回帳本。'),
('取消訂閱會失去資料嗎？','訂閱到期不會刪除本機既有帳本，仍可匯出備份。'),
('網站的試算數字會匯入 App 嗎？','不會。網頁試算只供估算，請在 App 中自行記錄當日營運資料。')]
for i,product in enumerate(products,1):
    slug,name,kind,desc,link,status=[product[k] for k in ('slug','name','category','description','store','status')]
    assert status in {'已上架','開發中','原型','試用版','內部使用','品牌介紹'}
    assert (status=='已上架')==bool(link)
    assert not link or link.startswith('https://apps.apple.com/')
    assert slug.isascii() and slug.isalnum() and (not link or link.startswith('https://'))
    path=slug+'/'
    items.append({'@type':'ListItem','position':i,'name':name,'url':root+path})
    name,kind,desc,link=map(html.escape,(name,kind,desc,link))

    group='live' if link else ('brand' if slug=='qiaoyu' else 'dev')
    cards+=f'<a class="card" data-group="{group}" href="/{path}"><small>{i:02}　{kind}</small><h3>{name}</h3><p>{desc}</p><span>{status}　↗</span></a>'
    data={'@type':'WebPage','name':name,'description':desc}
    extra=''
    if link:
        data.update({'@type':'SoftwareApplication','operatingSystem':'iOS','downloadUrl':link})
    if slug=='stall':
        data.update({'@type':'SoftwareApplication','applicationCategory':'BusinessApplication','operatingSystem':'iOS','downloadUrl':link})
        data.update(softwareVersion='1.0.1',operatingSystem='iOS 17+, iPadOS 17+',offers=[{'@type':'Offer','name':label,'price':price,'priceCurrency':'TWD','url':link} for label,price in [('PRO 月繳',99),('PRO 年繳',1089)]])
        extra='''<p class="note">台灣 App Store　／　版本 1.0.1　／　iPhone、iPad<br>PRO 月繳 NT$99 或年繳 NT$1,089。符合資格的新訂閱者可試用一個月，期滿自動續訂。</p>
<h2>從開攤到收攤</h2>
<h3>開攤前，先記找零金</h3><p>準備 2,000 元找零，收攤清點有 9,500 元。假設中間沒有動用現金，也沒有其他現金進出，今天的現金銷售就是 7,500 元。平台收入另外記錄。</p>
<h3>進貨和耗用分開看</h3><p>整箱食材今天到貨，只用了一半。記下進貨和實際耗用，剩下的留在庫存，才看得出這一攤的成本。</p>
<h3>換地點，也能分開記帳</h3><p>為不同攤位建立帳本，分別檢視日、週、月、年的營收、毛利與稅前淨利。</p>'''+guide+'''

<h2>第一次使用怎麼開始？</h2><p>從 20 種業別範本挑選合適的品項，再按自己的菜單調整。收攤時核對現金和平台收入，檢查是否還有未分類的成本。</p>
<h2>下載前常見問題</h2>''' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)
        extra+='<h2>記帳教學</h2>'+reads+'<p>功能與價格依台灣 App Store 為準。營運分析供日常管理參考。</p>'+cta_store
    if slug=='qiaoyu':
        extra='<h2>百元套餐怎麼選？</h2><p>A 餐為翅腿 11 支，B 餐為翅腿 5 支加三節翅 5 支，C 餐為三節翅 9 支。各餐 NT$100，實際價格與供應以現場為準。</p><p>採流動出攤，暫無本週場次公告。</p>'
    cta=f'<a class="btn" href="{link}">前往 App Store 下載 ↗</a>' if link else ('<p>本站尚未提供公開下載。</p>' if slug!='qiaoyu' else '')
    save(path,('攤商記帳王 PRO｜夜市擺攤記帳 App、進貨庫存與淨利分析｜瀚本數位' if slug=='stall' else name+'｜'+kind+'・瀚本數位'),desc,f'<article class="article"><small>{kind}　／　{status}</small><h1>{name}</h1><p>{desc}</p>{cta}{extra}</article>',data)
save('','瀚本數位｜攤商記帳王 PRO、擺攤損益試算與生活工具','查詢攤商記帳王 PRO 的功能、訂閱費用與 iPhone 下載方式，免費試算擺攤損益，探索更多生活工具與嘉義美食。',f'''
<div class="hero"><div><small>本期主打　／　攤商記帳王 PRO</small><h1>今天收攤，<br><em>賺了多少？</em></h1><p>把現金、平台收入和攤租分開記，扣掉食材與日常開銷，看清每次出攤的成果。</p><a class="btn" href="/stall/">查看攤商記帳王 ↗</a><a class="second" href="/profit/">先算一筆 →</a></div><img src="/market.svg" alt="市集攤車與手機損益圖表示意"></div>
<section><small>經營筆記　／　實例教學</small><h2>收攤後，先看這三筆帳</h2>{reads}</section>
<section id="products"><small>產品目錄</small><h2>擺攤生意與日常生活</h2><div id="filters" hidden><button data-show="all" aria-pressed="true">全部</button><button data-show="live">已上架</button><button data-show="dev">未公開上架</button><button data-show="brand">品牌</button></div><div class="grid">{cards}</div></section>{guide}''',{'@type':'ItemList','itemListElement':items})
fields=''.join(f'<label>{k}<input type="number" min="0" max="999999999" required step="0.01" value="{v}"></label>' for k,v in zip(['當日營收','食材及包材耗用','攤位租金','其他費用'],[10000,5500,600,700]))
save('profit/','擺攤一天賺多少？免費夜市攤販損益試算｜瀚本數位','輸入當天營收、實際耗用、攤租和其他費用，試算收攤後的結餘。',f'''<article class="article"><small>免費試算　／　新台幣</small><h1>擺攤一天賺多少？</h1><p>範例中，賣了 10,000 元，扣掉 5,500 元耗用、600 元攤租與 700 元其他費用，剩下 3,200 元。把下面的數字換成你的就能試算。資料只在本頁計算。</p>
<form onsubmit="return false">{fields}<output aria-live="polite">當日結餘　NT$3,200</output><button class="btn" type="reset">還原範例</button></form><p>其他費用可含油錢、人事、平台手續費與每日分攤的固定開銷。未列入的成本、自己的工時和稅金都會影響實際收益。</p>
<h2>如何算出今天的耗用？</h2><p>用期初庫存成本加上今天進貨，再扣掉收攤時的剩餘庫存成本。例如早上有 3,000 元存貨，今天補貨 4,000 元，晚上剩 1,500 元，當日耗用就是 5,500 元。</p>
<a class="btn" href="/stall/">用攤商記帳王記錄每次出攤 →</a></article>
<script>
const form=document.querySelector('form'),out=document.querySelector('output');
function calc(){{
const [sales,cost,rent,fees]=Array.from(form.querySelectorAll('input'),x=>Math.round(x.valueAsNumber*100));
out.value=form.checkValidity()?'當日結餘　NT$'+((sales-cost-rent-fees)/100).toLocaleString('zh-TW'):'請完整填入非負金額，最多兩位小數';
}}
form.oninput=calc;form.onreset=()=>setTimeout(calc);calc()
</script>''',{'@type':'WebPage','name':'擺攤損益試算'})

save('stats/','本機流量與隱私設定｜瀚本數位','檢查本機紀錄與統計偏好。','''<article class="article"><small>隱私與偏好設定</small><h1>這台裝置的瀏覽紀錄</h1><p>以下只統計目前瀏覽器的頁面瀏覽、來源類別、試算使用與按鈕點擊。點擊商店不代表已下載或訂閱。清除瀏覽器資料後紀錄會消失。</p><p id="notice">目前未連接 Google Analytics。本站不記錄輸入的金額。</p><button id="toggle">本機紀錄</button> <button id="clear">清除紀錄</button> <button id="cloud" hidden></button><pre id="totals"></pre><noscript>此瀏覽器停用了 JavaScript，未啟用追蹤。</noscript></article>''',{'@type':'WebPage','name':'流量與隱私'})
tree=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for url in urls: ET.SubElement(ET.SubElement(tree,'url'),'loc').text=url
ET.ElementTree(tree).write('sitemap.xml',encoding='utf-8',xml_declaration=True)
Path('robots.txt').write_text('User-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: *\nAllow: /\nSitemap: '+root+'sitemap.xml\n')
