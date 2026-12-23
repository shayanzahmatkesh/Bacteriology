"""Browser checks for the seasonal rooms and paragraph-review workflow."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def main():
    results = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe')
        page = browser.new_page(viewport={'width': 1440, 'height': 900})
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto('http://127.0.0.1:8000/')
        page.wait_for_selector('.santa-crossing', state='attached')
        page.wait_for_function("!document.querySelector('.santa-crossing')", timeout=15000)
        results.append('Santa exits and is removed after one crossing')
        assert page.locator('#snowCanvas').evaluate('(el)=>getComputedStyle(el).pointerEvents') == 'none'
        for mode in ['fa', 'en', 'bilingual']:
            page.locator(f'[data-lang-switch="{mode}"]').click()
            for room in ['christmas', 'yalda']:
                page.locator(f'[data-season="{room}"]').click()
                page.wait_for_selector('.seasonal-dialog[open]')
                text = page.locator('.seasonal-reading').inner_text()
                if mode == 'en':
                    assert not any('\u0600' <= char <= '\u06ff' for char in text), text[:100]
                if mode == 'fa':
                    assert not any('A' <= char <= 'Z' or 'a' <= char <= 'z' for char in text), text[:100]
                assert page.locator('.seasonal-reading section').count() == 5
                page.keyboard.press('Escape')
                assert page.locator('dialog[open]').count() == 0
            results.append('Seasonal language and keyboard closing: ' + mode)
        for width in [1440, 1024, 390]:
            page.set_viewport_size({'width': width, 'height': 900})
            page.goto('http://127.0.0.1:8000/#mod8')
            page.wait_for_selector('#ch8-s1')
            if width > 768:
                delta = page.locator('#qnavChapterBadge').evaluate('(el)=>{const r=el.getBoundingClientRect(),p=el.parentElement.getBoundingClientRect();return Math.abs((r.left+r.right-p.left-p.right)/2)}')
                assert delta < 1, delta
            assert page.locator('body').evaluate('(el)=>getComputedStyle(el).fontFamily').lower().find('estedad') == -1
            results.append('Guide badge and font: ' + str(width))
        page.set_viewport_size({'width': 1440, 'height': 900})
        for mode in ['fa', 'en', 'bilingual']:
            page.locator(f'[data-lang-switch="{mode}"]').click()
            page.locator('[data-qfilter="تألیفی — درک مطلب موضوعی"]').click()
            page.locator('#quizResetBtn').click()
            page.locator('[data-qfilter="تألیفی — درک مطلب موضوعی"]').click()
            page.locator('.quiz-opt-btn').first.click()
            page.locator('.quiz-ref-btn').first.click()
            passage = page.locator('.answer-passage-active')
            assert passage.count() == 1
            assert passage.is_visible()
            assert passage.get_attribute('id').startswith('passage-')
            assert page.locator('#returnQuizFab').is_visible()
            page.locator('#returnQuizFab').click()
            saved = page.evaluate("JSON.parse(localStorage.getItem('bact_studied_passages'))")
            assert saved
            assert page.locator('.answer-passage-active').count() == 0
            results.append('Review, highlight, mark studied, return: ' + mode)
        assert not errors, errors
        browser.close()
    report = {'passed': results, 'pageErrors': errors}
    (ROOT / 'python/special_features_audit.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
