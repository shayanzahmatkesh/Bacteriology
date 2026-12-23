"""Stable paragraph anchors and bilingual, source-grounded topic-recognition items.

These are explicitly reading questions, not fabricated clinical vignettes.
Existing clinical items retain their own wording and receive best-match references.
"""
import hashlib
import html
import re
from html.parser import HTMLParser


class Passages(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.items = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ('img', 'br', 'hr', 'input', 'source', 'meta', 'link', 'wbr'):
            return
        entry = {'tag': tag, 'attrs': attrs, 'text': []}
        self.stack.append(entry)

    def handle_data(self, text):
        for entry in self.stack:
            entry['text'].append(text)

    def handle_endtag(self, tag):
        index = next((i for i in range(len(self.stack)-1, -1, -1) if self.stack[i]['tag'] == tag), None)
        if index is None:
            return
        entry = self.stack[index]
        if tag in ('p', 'li', 'tr') and entry['attrs'].get('id', '').startswith('passage-'):
            text = re.sub(r'\s+', ' ', ''.join(entry['text'])).strip()
            if len(text) >= 45:
                fa = len(re.findall(r'[\u0600-\u06ff]', text))
                self.items.append({'id': entry['attrs']['id'], 'text': text, 'lang': 'fa' if fa else 'en'})
        del self.stack[index:]


def words(text):
    return set(re.findall(r'[a-z0-9\u0600-\u06ff]{4,}', text.lower()))


def prepare_passage_questions(sections, quiz, chapter):
    all_passages = []
    for section in sections:
        counter = 0
        def anchor(match):
            nonlocal counter
            counter += 1
            return f'<{match[1]} id="passage-{section["id"]}-{counter}"{match[2]}>'
        section['html'] = re.sub(r'<(p|li|tr)(\s[^>]*|)>', anchor, section['html'])
        parser = Passages()
        parser.feed(section['html'])
        section_passages = parser.items
        all_passages.extend((section['id'], p) for p in section_passages)
        fa = [p for p in section_passages if p['lang'] == 'fa']
        en = [p for p in section_passages if p['lang'] == 'en']
        if not fa or not en:
            continue
        # Prefer compact substantive paragraphs over list containers with many children.
        fa.sort(key=lambda p: (len(p['text']) > 1200, len(p['text'])))
        en.sort(key=lambda p: (len(p['text']) > 1200, len(p['text'])))
        other = [s for s in sections if s['id'] != section['id']]
        distractors = [{'fa': s['titleFa'], 'en': s['titleEn']} for s in other[:3]]
        if len(distractors) < 3:
            distractors.append({'fa': 'ساختار و عملکرد ویروس‌ها', 'en': 'Viral structure and function'})
        if len(distractors) < 3:
            continue
        correct = (chapter + counter) % 4
        options = distractors[:3]
        options.insert(correct, {'fa': section['titleFa'], 'en': section['titleEn']})
        qid = f'authored-reading-ch{chapter}-{section["id"]}'
        quiz.append({
            'id': qid, 'sectionId': section['id'], 'source': 'authored',
            'catFa': 'تألیفی — درک مطلب موضوعی', 'catEn': 'Authored — Topic Comprehension',
            'stemFa': 'متن زیر از کدام مبحث این جزوه انتخاب شده است؟\n' + fa[0]['text'],
            'stemEn': 'From which topic in this guide is the following passage taken?\n' + en[0]['text'],
            'options': options, 'correctIndex': correct,
            'rationaleFa': 'گزینه صحیح: ' + section['titleFa'] + '\nتحلیل علمی: این عبارت مستقیماً از متن همین مبحث انتخاب شده است. برای مشاهدهٔ بافت کامل، مرور در جزوه را انتخاب کنید.\nرد سایر گزینه‌ها: عنوان‌های دیگر به مباحث متفاوتی اشاره می‌کنند؛ این سؤال جایگاه متن در ساختار جزوه را می‌سنجد، نه برتری بالینی یک درمان.',
            'rationaleEn': 'Correct answer: ' + section['titleEn'] + '\nScientific analysis: This passage is quoted directly from this topic. Use Review in guide to read it in context.\nOther options: The other titles refer to different topics. This item assesses topic recognition, not the clinical superiority of a treatment.',
            'refAnchorId': fa[0]['id'], 'refAnchorEn': en[0]['id'],
            'refQuoteFa': fa[0]['text'], 'refQuoteEn': en[0]['text'],
            'referenceStatus': 'direct-source',
        })
    for question in quiz:
        if question.get('refAnchorId'):
            continue
        candidates = [(sid, p) for sid, p in all_passages if sid == question.get('sectionId')]
        option = question.get('options', [])[question['correctIndex']]
        query = words(question.get('stemFa', '') + ' ' + question.get('stemEn', '') + ' ' + option['fa'] + ' ' + option['en'])
        for lang, field, quote_field in [('fa', 'refAnchorId', 'refQuoteFa'), ('en', 'refAnchorEn', 'refQuoteEn')]:
            ranked = sorted((p for _, p in candidates if p['lang'] == lang),
                            key=lambda p: (len(words(p['text']) & query), -len(p['text'])), reverse=True)
            if ranked and words(ranked[0]['text']) & query:
                question[field] = ranked[0]['id']
                question[quote_field] = ranked[0]['text']
                question['referenceStatus'] = 'automatic-match-needs-editorial-verification'
    return quiz
