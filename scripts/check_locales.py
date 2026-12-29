"""Check generated languages, policy sections, links, and branding without dependencies."""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
PAGES = ['index', 'support', 'account-deletion', 'privacy-choices', 'privacy-policy', 'terms-and-conditions']
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}


class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.sections, self.languages = [], [], [], []
        self.stack = []
        self.lang = None
        self.feed(source)
        assert not self.stack, self.stack

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag not in VOID:
            self.stack.append(tag)
        if tag == 'html':
            self.lang = attrs.get('lang')
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'section' and 'id' in attrs:
            self.sections.append(attrs['id'])
        if tag == 'a':
            self.links.append(attrs['href'])
            if 'hreflang' in attrs:
                self.languages.append((attrs['hreflang'], attrs['href'], attrs.get('aria-current')))
        if tag in ['script', 'link']:
            self.links.append(attrs.get('src', attrs.get('href')))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        assert self.stack and self.stack[-1] == tag, (tag, self.stack)
        self.stack.pop()


def main():
    documents = {}
    for language in ['en', 'ko', 'zh', 'ja']:
        for page in PAGES:
            path = ROOT / ('' if language == 'en' else language) / (page + '.html')
            source = path.read_text(encoding='utf-8')
            document = Document(source)
            assert document.lang == language, path
            assert len(document.ids) == len(set(document.ids)), path
            assert not re.search(r'Co\.,Ltd|주식회사|IN&amp;OUT(?! Recollector)|\{\{|\ufffd', source), path
            assert 'IN&amp;OUT Recollector' in source, path
            assert [entry[0] for entry in document.languages] == ['en', 'ko', 'zh', 'ja'], path
            assert [entry[0] for entry in document.languages if entry[2] == 'page'] == [language], path
            documents[path.resolve()] = document
    for path, document in documents.items():
        for href in document.links:
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc:
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            assert target.is_file(), (path, href)
            if parsed.fragment and target in documents:
                assert unquote(parsed.fragment) in documents[target].ids, (path, href)
        if path.stem in ['privacy-policy', 'terms-and-conditions']:
            english = documents[(ROOT / path.name).resolve()]
            assert document.sections == english.sections, path
            assert len(document.sections) == 12, path
            assert {url for url in document.links if url.startswith('https:')} == {url for url in english.links if url.startswith('https:')}, path
    print(f'Validated {len(documents)} pages: HTML nesting, language buttons, local links/assets, anchors, legal sections, provider URLs, and branding.')


if __name__ == '__main__':
    main()
