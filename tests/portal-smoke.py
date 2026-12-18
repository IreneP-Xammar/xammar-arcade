from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
root = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]; self.images=[]; self.styles=[]; self.ids=set(); self.cards=0
        self.external=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids.add(a['id'])
        if tag=='a':
            href=a.get('href')
            assert href and href!='#'
            self.links.append(href)
            if urlparse(href).scheme: self.external.append(href)
        if tag=='img':
            assert 'alt' in a
            self.images.append(a['src'])
        if tag=='link' and a.get('rel')=='stylesheet': self.styles.append(a['href'])
        if tag=='article' and 'project-card' in a.get('class','').split(): self.cards+=1
        assert tag not in ['script','iframe','form'], tag
page=Page(); page.feed((root/'index.html').read_text())
assert page.cards==3
assert page.external==['https://irenep-xammar.github.io/-fisica-quimica-3eso/']
for url in page.links:
    if url.startswith('#'): assert url[1:] in page.ids, url
    elif not urlparse(url).scheme: assert (root/url).is_file(), url
for file in page.images+page.styles: assert (root/file).is_file(), file
assert 'assets/logo-institut.png' in page.images
assert 'lang="ca"' in (root/'index.html').read_text()
assert (root/'assets/aprenentatge-en-joc.webp').stat().st_size<400000
print('PASS: tres fitxes, un únic enllaç extern verificat, ancoratges i recursos locals, text alternatiu, català i absència de registre o scripts.')
