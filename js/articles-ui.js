/* ==========================================================================
   Medical Bacteriology Portal — Standalone Professor Articles Reader
   Lazy-loads js/articles-data.js ONLY when opened (0 KB on initial page load).
   ========================================================================== */
(function () {
  'use strict';

  let loaded = false;
  let loadPromise = null;
  let activeArticleId = null;
  let modalEl = null;

  function loadArticlesData() {
    if (loaded && Array.isArray(window.BACT_ARTICLES)) return Promise.resolve(window.BACT_ARTICLES);
    if (loadPromise) return loadPromise;
    loadPromise = new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = 'js/articles-data.js';
      s.async = true;
      s.onload = () => {
        loaded = true;
        resolve(window.BACT_ARTICLES || []);
      };
      s.onerror = () => {
        loadPromise = null;
        reject(new Error('Failed to load articles data'));
      };
      document.head.appendChild(s);
    });
    return loadPromise;
  }

  function ensureModal() {
    if (modalEl) return modalEl;
    const wrap = document.createElement('div');
    wrap.id = 'articlesModal';
    wrap.className = 'articles-modal hidden';
    wrap.setAttribute('role', 'dialog');
    wrap.setAttribute('aria-modal', 'true');
    wrap.setAttribute('aria-label', 'مقالات علمی استاد با ترجمه فارسی');
    wrap.innerHTML = `
      <div class="articles-backdrop" data-art-close="1"></div>
      <div class="articles-shell">
        <div class="articles-header">
          <div class="articles-header-title">
            <span aria-hidden="true" style="font-size:1.3rem">📑</span>
            <div>
              <h2 class="lang-fa">مقالات علمی استاد (ترجمهٔ کامل فارسی و متن انگلیسی)</h2>
              <h2 class="lang-en">Course Scientific Articles (Persian Translation &amp; English Text)</h2>
              <p class="articles-sub lang-fa">جداشده از متن اصلی جزوه برای مطالعهٔ متمرکز و منظم</p>
              <p class="articles-sub lang-en">Separated from core lecture chapters for focused study</p>
            </div>
          </div>
          <div class="articles-header-actions">
            <div class="segmented-control articles-lang-ctrl" role="group" aria-label="زبان مقاله">
              <button type="button" class="seg-btn" data-art-lang="bilingual">دوزبانه</button>
              <button type="button" class="seg-btn" data-art-lang="fa">FA</button>
              <button type="button" class="seg-btn" data-art-lang="en">EN</button>
            </div>
            <button type="button" class="icon-btn articles-close-btn" data-art-close="1" aria-label="بستن" title="بستن (Esc)">✕</button>
          </div>
        </div>
        <div id="articlesTabs" class="articles-tabs" role="tablist"></div>
        <div id="articlesBody" class="articles-body">
          <div class="articles-loading">در حال بارگذاری مقالات...</div>
        </div>
      </div>
    `;
    document.body.appendChild(wrap);
    modalEl = wrap;

    wrap.addEventListener('click', (e) => {
      if (e.target.closest('[data-art-close]')) {
        closeArticles();
        return;
      }
      const tab = e.target.closest('[data-art-tab]');
      if (tab) {
        selectArticle(tab.getAttribute('data-art-tab'));
        return;
      }
      const langBtn = e.target.closest('[data-art-lang]');
      if (langBtn) {
        const mode = langBtn.getAttribute('data-art-lang');
        const mainBtn = document.querySelector(`[data-lang-switch="${mode}"]`);
        if (mainBtn) mainBtn.click();
        else document.documentElement.setAttribute('data-lang-mode', mode);
        syncLangButtons();
        return;
      }
      const jumpBtn = e.target.closest('[data-art-jump-mod]');
      if (jumpBtn) {
        const modId = jumpBtn.getAttribute('data-art-jump-mod');
        closeArticles();
        const card = document.querySelector(`[data-mod="${modId}"] .pmod-btn.is-primary, [data-mod="${modId}"]`);
        if (card) card.click();
      }
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && modalEl && !modalEl.classList.contains('hidden')) {
        closeArticles();
      }
    });

    return modalEl;
  }

  function syncLangButtons() {
    if (!modalEl) return;
    const cur = document.documentElement.getAttribute('data-lang-mode') || 'fa';
    modalEl.querySelectorAll('[data-art-lang]').forEach((b) => {
      b.classList.toggle('active', b.getAttribute('data-art-lang') === cur);
    });
  }

  function renderTabs(list) {
    const tabsEl = modalEl.querySelector('#articlesTabs');
    tabsEl.innerHTML = list.map((a) => `
      <button type="button" class="articles-tab ${a.id === activeArticleId ? 'active' : ''}" data-art-tab="${a.id}" role="tab">
        <span class="art-tab-num">${a.num}</span>
        <span class="lang-fa">${a.titleFa}</span>
        <span class="lang-en">${a.titleEn}</span>
      </button>
    `).join('');
  }

  function renderArticle(art) {
    const bodyEl = modalEl.querySelector('#articlesBody');
    const tagsHtml = (art.tagsFa || []).map((t) => `<span class="art-tag">${t}</span>`).join('');
    const doiUrl = art.doi ? `https://doi.org/${encodeURIComponent(art.doi)}` : '';
    bodyEl.innerHTML = `
      <article class="art-reader">
        <header class="art-meta-card">
          <div class="art-meta-top">
            <span class="art-badge">مقالهٔ ${art.num} از ۳ • ${art.year}</span>
            <button type="button" class="art-jump-btn" data-art-jump-mod="${art.relatedModId}">
              <span>📖</span>
              <span class="lang-fa">رفتن به ${art.relatedTitleFa}</span>
              <span class="lang-en">Open Related Chapter</span>
            </button>
          </div>
          <h3 class="art-title-fa">${art.titleFa}</h3>
          <p class="art-title-en" dir="ltr">${art.titleEn}</p>
          <div class="art-citation" dir="ltr">
            <strong>Authors:</strong> ${art.authors} &nbsp;•&nbsp;
            <strong>Journal:</strong> ${art.journal} (${art.year})
            ${doiUrl ? ` &nbsp;•&nbsp; <a href="${doiUrl}" target="_blank" rel="noopener noreferrer">DOI: ${art.doi}</a>` : ''}
          </div>
          <div class="art-tags">${tagsHtml}</div>
        </header>
        <div class="art-content section-body">
          <div class="art-fa-wrap lang-fa">${art.htmlFa || ''}</div>
          ${art.htmlEn ? `<div class="art-en-wrap lang-en" dir="ltr">${art.htmlEn}</div>` : ''}
        </div>
      </article>
    `;
    bodyEl.scrollTop = 0;
  }

  function selectArticle(id) {
    const list = window.BACT_ARTICLES || [];
    const found = list.find((a) => a.id === id) || list[0];
    if (!found) return;
    activeArticleId = found.id;
    renderTabs(list);
    renderArticle(found);
    syncLangButtons();
  }

  async function openArticles(articleId) {
    const m = ensureModal();
    m.classList.remove('hidden');
    document.body.style.overflow = 'hidden';
    syncLangButtons();
    const bodyEl = m.querySelector('#articlesBody');
    if (!loaded) {
      bodyEl.innerHTML = '<div class="articles-loading">در حال بارگذاری مقالات علمی استاد...</div>';
    }
    try {
      const list = await loadArticlesData();
      selectArticle(articleId || activeArticleId || (list[0] && list[0].id));
    } catch (err) {
      bodyEl.innerHTML = '<div class="articles-loading">بارگذاری مقالات ناموفق بود؛ لطفاً اتصال اینترنت را بررسی کنید.</div>';
    }
  }

  function closeArticles() {
    if (!modalEl) return;
    modalEl.classList.add('hidden');
    document.body.style.overflow = '';
  }

  window.openBactArticles = openArticles;

  document.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-open-article], #openArticlesBtn');
    if (!btn) return;
    e.preventDefault();
    const artId = btn.getAttribute('data-open-article') || null;
    openArticles(artId);
  });
})();
