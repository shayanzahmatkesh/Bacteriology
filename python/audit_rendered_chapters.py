"""Exercise every chapter in a real browser and record actionable render defects."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def main():
    report = {'chapters': [], 'errors': []}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe')
        page = browser.new_page(viewport={'width': 1366, 'height': 900})
        page.route('https://i.ytimg.com/**', lambda route: route.abort())
        page.on('pageerror', lambda error: report['errors'].append(str(error)))
        for chapter in range(1, 25):
            page.goto(f'http://127.0.0.1:8000/#mod{chapter}')
            page.wait_for_function('(chapter) => !!document.querySelector(`#ch${chapter}-s1`)', arg=chapter, timeout=45000)
            page.wait_for_selector('#atlasMain mjx-container', state='attached', timeout=45000)
            page.wait_for_function("window.MathJax && window.MathJax.startup && window.MathJax.startup.document.math && !document.querySelector('#atlasMain .mt-formula:not(:has(mjx-container))')", timeout=45000)
            result = page.evaluate(r"""() => {
                const root = document.querySelector('#atlasMain');
                const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
                const raw = []; let node;
                while ((node = walker.nextNode())) {
                    if (node.parentElement.closest('mjx-container,script,style,code,pre,textarea,[contenteditable="true"]')) continue;
                    if (/\$[^$]+\$|\\(?:frac|quad|cdot|text|log)\b/.test(node.textContent)) raw.push(node.textContent.slice(0, 180));
                }
                const emptyLabels = [...root.querySelectorAll('li')].filter(li => {
                    const text = li.textContent.trim();
                    return text.length < 120 && /[:：]$/.test(text) && !li.querySelector('ul,ol,.sub-item');
                }).map(li => li.textContent.trim());
                return {
                    chapter: location.hash, formulas: root.querySelectorAll('mjx-container').length,
                    mathErrors: [...root.querySelectorAll('[data-mjx-error], [data-mml-node="merror"]')].map(n => n.textContent.slice(0, 180)),
                    raw, emptyLabels, videos: document.querySelectorAll('.yt-card').length,
                    duplicateIDs: [...document.querySelectorAll('[id]')].map(n=>n.id).filter((id,i,all)=>all.indexOf(id)!==i),
                    overflow: document.documentElement.scrollWidth > innerWidth + 2
                };
            }""")
            report['chapters'].append(result)
            page.set_viewport_size({'width': 390, 'height': 844})
            result['mobileOverflow'] = page.evaluate('document.documentElement.scrollWidth > innerWidth + 2')
            page.set_viewport_size({'width': 1366, 'height': 900})
            print(json.dumps(result, ensure_ascii=False))
        browser.close()
    path = ROOT / 'python/render_audit.json'
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Report:', path)


if __name__ == '__main__':
    main()
