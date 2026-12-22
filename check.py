import json,re
from pathlib import Path
import xml.etree.ElementTree as ET
root='https://grost9999-coder.github.io/'
pages=list(Path('.').rglob('index.html'))
expected=set()
for f in pages:
 s=f.read_text()
 if '此頁已停止展示' in s:
  assert 'noindex' in s and 'href="/"' in s
  continue
 url=root+str(f).removesuffix('index.html')
 if 'noindex' not in s:expected.add(url)
 assert f'rel="canonical" href="{url}"' in s and s.count('<h1>')==1,f
 assert json.loads(re.search('ld\\+json">(.*?)</script>',s)[1])['@graph'][0]['url']==url
 for target in re.findall('(?:href|src)="(/.*?)"',s):
  path=target[1:].split('#')[0]
  assert Path(path).is_file() or (Path(path)/'index.html').is_file(),(f,path)
 assert 'stats.js' in s
assert expected=={x[0].text for x in ET.parse('sitemap.xml').getroot()}
assert 'google-site-verification' in Path('index.html').read_text().split('</head>')[0]
assert 'OAI-SearchBot' in Path('robots.txt').read_text()
for item in json.loads(Path('products.json').read_text()):
 s=(Path(item['slug'])/'index.html').read_text()
 assert ('href="https://apps.apple.com/' in s)==(item['status']=='已上架'),item['slug']
assert Path('index.html').read_text().count('data-group="live"')==1
assert '開發中' not in Path('index.html').read_text()
print(len(pages),'pages',len(expected),'indexable')
assert set(Path('sitemap.txt').read_text().splitlines())==expected
assert all((Path(x)/'index.html').exists() for x in ('stall','profit','guides'))
assert all(Path(x).exists() for x in ('share.jpg','digital.jpg','ui.js'))
