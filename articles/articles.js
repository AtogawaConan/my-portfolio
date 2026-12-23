const categoryNames = {
  programming: "キョウプロ",
  math: "数学",
  other: "その他"
};

const FALLBACK_ARTICLES = [
  {
    id: "abc489-first-brown",
    category: "programming",
    title: "ABC489で初4冠・初入茶を達成しました",
    description: "2026/12/20のABC489でRating 434（8級）に到達した振り返りと学習メモ。",
    date: "2026-12-21",
    file: "abc489-first-brown.html",
    status: "published"
  }
];

async function loadArticles() {
  const candidates = location.pathname.includes("/articles/")
    ? ["articles.json", "../articles/articles.json"]
    : ["articles/articles.json", "./articles/articles.json"];

  for (const url of candidates) {
    try {
      const res = await fetch(url, { cache: "no-store" });
      if (res.ok) {
        const data = await res.json();
        if (Array.isArray(data) && data.length > 0) return data;
      }
    } catch (_) {}
  }
  return FALLBACK_ARTICLES;
}

function esc(v) {
  return String(v ?? "").replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}

function cardHTML(a, prefix) {
  const cat = a.category || "other";
  const label = categoryNames[cat] || "その他";
  const href = `${prefix}${encodeURIComponent(cat)}/${encodeURIComponent(a.file)}`;
  return `
    <a class="tg-card tg-card--editorial" href="${href}">
      <div class="tg-card-top">
        <span class="tg-chip">${esc(label)}</span>
        <time>${esc(a.date)}</time>
      </div>
      <div class="tg-card-body">
        <h3>${esc(a.title)}</h3>
        <p>${esc(a.description)}</p>
      </div>
      <span class="tg-card-cta">READ ARTICLE →</span>
    </a>
  `;
}

async function renderLatestArticles(limit = 3) {
  const el = document.querySelector("#latest-article-list");
  if (!el) return;
  const items = (await loadArticles())
    .filter(a => a.status !== "draft")
    .sort((a, b) => b.date.localeCompare(a.date))
    .slice(0, limit);

  el.innerHTML = items.map(a => cardHTML(a, "articles/")).join("");
}

async function initArticlesPage(initialCategory = "all") {
  const el = document.querySelector("#article-list");
  const inp = document.querySelector("#article-search-input");
  const sel = document.querySelector("#article-category-select");
  if (!el) return;

  const q = new URLSearchParams(location.search).get("cat");
  if (sel) sel.value = (q && categoryNames[q]) ? q : initialCategory;

  const items = (await loadArticles()).filter(a => a.status !== "draft");

  const draw = () => {
    const kw = (inp ? inp.value : "").trim().toLowerCase();
    const cat = sel ? sel.value : "all";
    const list = [...items]
      .sort((a, b) => b.date.localeCompare(a.date))
      .filter(a =>
        (cat === "all" || a.category === cat) &&
        (!kw || `${a.title} ${a.description} ${a.date} ${categoryNames[a.category] || ""}`.toLowerCase().includes(kw))
      );

    if (!list.length) {
      el.innerHTML = '<div class="tg-card tg-card--editorial"><p>一致する記事がありません。</p></div>';
      return;
    }
    el.innerHTML = list.map(a => cardHTML(a, "")).join("");
  };

  if (inp) inp.addEventListener("input", draw);
  if (sel) sel.addEventListener("change", draw);
  draw();
}
