// =========== Theme Toggle ===========
(function() {
  const stored = localStorage.getItem('theme');
  if (stored === 'light') document.documentElement.setAttribute('data-theme', 'light');
})();

function toggleTheme() {
  const cur = document.documentElement.getAttribute('data-theme');
  if (cur === 'light') {
    document.documentElement.removeAttribute('data-theme');
    localStorage.setItem('theme', 'dark');
  } else {
    document.documentElement.setAttribute('data-theme', 'light');
    localStorage.setItem('theme', 'light');
  }
}

// =========== Search ===========
let SEARCH_INDEX = null;
async function loadIndex() {
  if (SEARCH_INDEX) return SEARCH_INDEX;
  const base = document.body.getAttribute('data-base') || '';
  const r = await fetch(base + 'assets/search-index.json');
  SEARCH_INDEX = await r.json();
  return SEARCH_INDEX;
}

function setupSearch() {
  const input = document.getElementById('search-input');
  const results = document.getElementById('search-results');
  if (!input) return;

  input.addEventListener('focus', loadIndex);
  input.addEventListener('input', async (e) => {
    const q = e.target.value.trim().toLowerCase();
    if (!q) { results.classList.remove('open'); return; }
    const idx = await loadIndex();
    const matches = idx.filter(item => {
      return item.title.toLowerCase().includes(q) ||
             (item.keywords || '').toLowerCase().includes(q) ||
             item.summary.toLowerCase().includes(q);
    }).slice(0, 8);

    if (matches.length === 0) {
      results.innerHTML = '<div style="padding:16px;color:var(--text-faint);font-size:14px;">No matches.</div>';
    } else {
      const base = document.body.getAttribute('data-base') || '';
      results.innerHTML = matches.map(m =>
        `<a href="${base}topics/${m.slug}.html"><div class="res-title">${m.title}</div><div class="res-chapter">${m.chapter}</div></a>`
      ).join('');
    }
    results.classList.add('open');
  });

  document.addEventListener('click', (e) => {
    if (!input.contains(e.target) && !results.contains(e.target)) {
      results.classList.remove('open');
    }
  });
}

// =========== TOC active highlighting ===========
function setupTOC() {
  const links = document.querySelectorAll('.toc-rail a');
  if (!links.length) return;
  const headings = Array.from(document.querySelectorAll('.article h2, .article h3'))
    .filter(h => h.id);

  function onScroll() {
    const y = window.scrollY + 120;
    let active = headings[0];
    for (const h of headings) {
      if (h.offsetTop <= y) active = h;
    }
    if (!active) return;
    links.forEach(l => l.classList.remove('active'));
    const link = document.querySelector(`.toc-rail a[href="#${active.id}"]`);
    if (link) link.classList.add('active');
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
}

// =========== Mobile menu ===========
function toggleSidebar() {
  const sb = document.querySelector('.sidebar');
  if (sb) sb.classList.toggle('open');
}

document.addEventListener('DOMContentLoaded', () => {
  setupSearch();
  setupTOC();
});
