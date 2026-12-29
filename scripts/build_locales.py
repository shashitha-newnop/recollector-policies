"""Build static translated pages: python scripts/build_locales.py."""
import re
import runpy
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
PAGES = ['index', 'support', 'account-deletion', 'privacy-choices', 'privacy-policy', 'terms-and-conditions']
LANGUAGES = {'en': 'English', 'ko': '한국어', 'zh': '简体中文', 'ja': '日本語'}


def switcher(page, language, label):
    links = []
    for code, name in LANGUAGES.items():
        href = ('' if code == 'en' else code + '/') + page + '.html'
        if language != 'en':
            href = '../' + href
        current = ' aria-current="page"' if code == language else ''
        links.append(f'<a href="{href}" lang="{code}" hreflang="{code}"{current}>{name}</a>')
    return f'<nav class="language-switcher" aria-label="{label}"><span>{label}</span>' + ''.join(links) + '</nav>'


def main():
    for page in PAGES:
        path = ROOT / (page + '.html')
        source = path.read_text(encoding='utf-8')
        source = re.sub(r'IN&amp;OUT Co\.,Ltd\.(?: \((?:주식회사 인앤아웃|&#51452;&#49885;&#54924;&#49324;\s*&#51064;&#50532;&#50500;&#50883;)\))?', 'IN&amp;OUT Recollector', source)
        source = source.replace('IN&amp;OUT Recollector (주식회사 인앤아웃,', 'IN&amp;OUT Recollector (')
        source = source.replace('IN&amp;OUT Recollector ( the', 'IN&amp;OUT Recollector (the')
        source = source.replace('2026 IN&amp;OUT Recollector &middot; Recollector', '2026 IN&amp;OUT Recollector')
        source = source.replace('class="brand">RECOLLECTOR', 'class="brand">IN&amp;OUT Recollector')
        source = re.sub(r'<nav class="language-switcher".*?</nav>\s*', '', source, flags=re.S)
        source = source.replace('<main>', '<main>\n' + switcher(page, 'en', 'Language'))
        if 'language-switcher.js' not in source:
            source = source.replace('</head>', '<script src="language-switcher.js" defer></script>\n</head>')
        path.write_text(source, encoding='utf-8')

    for language in ['ko', 'zh', 'ja']:
        data = runpy.run_path(str(ROOT / 'translations' / (language + '.py')))['DATA']
        destination = ROOT / language
        destination.mkdir(exist_ok=True)
        for page in PAGES:
            item = data['pages'][page]
            navigation = ''.join(f'<a href="{name}.html">{escape(data["nav"][i])}</a>' for i, name in enumerate(PAGES))
            body = item['body']
            urls = {
                'firebase-links': ['https://firebase.google.com/docs/auth/flutter/phone-auth', 'https://firebase.google.com/support/privacy'],
                'provider-links': ['https://policies.google.com/privacy', 'https://www.apple.com/legal/privacy/', 'https://www.kakao.com/policy/privacy', 'https://channel.io/en/privacy'],
                'apple-eula': ['https://www.apple.com/legal/internet-services/itunes/dev/stdeula/'],
            }
            for key, values in urls.items():
                body = body.replace('{{' + key + '}}', ' ; '.join(f'<a href="{url}">{url}</a>' for url in values))
            email = 'mailto:nilupalakshantha50@gmail.com?subject=Recollector%20account%20deletion&body=' + quote(data['email_body'])
            body = body.replace('{{deletion-email}}', escape(email, quote=True))
            # Generate a matching contents list from the translated legal headings.
            if page in ['privacy-policy', 'terms-and-conditions']:
                entries = re.findall(r'<section id="([^"]+)"><h2>(.*?)</h2>', body)
                body = '<nav class="contents" aria-label="' + data['contents'] + '"><strong>' + data['contents'] + '</strong><ol>' + ''.join(f'<li><a href="#{key}">{heading}</a></li>' for key, heading in entries) + '</ol></nav>' + body
            date = data['effective'] if page in ['privacy-policy', 'terms-and-conditions'] else data['updated']
            document = f'''<!doctype html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(item['title'], quote=True)} | IN&amp;OUT Recollector">
<title>{escape(item['title'])} | IN&amp;OUT Recollector</title>
<link rel="stylesheet" href="../site.css">
<script src="../language-switcher.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main-content">{data['skip']}</a>
<main>
{switcher(page, language, data['language'])}
<nav class="site-nav" aria-label="{data['navigation']}">{navigation}</nav>
<header id="main-content" tabindex="-1"><div class="brand">IN&amp;OUT Recollector</div><h1>{escape(item['title'])}</h1><p class="meta">{date}</p></header>
{body}
<footer><p>&copy; 2026 IN&amp;OUT Recollector</p><nav aria-label="{data['navigation']}">{navigation}</nav></footer>
</main>
</body>
</html>
'''
            (destination / (page + '.html')).write_text(document, encoding='utf-8')


if __name__ == '__main__':
    main()
