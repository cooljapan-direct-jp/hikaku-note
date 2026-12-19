#!/usr/bin/env python3
"""静的ページ生成: index.html / 固定ページ / sitemap.xml / robots.txt。依存なし。"""
import json, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
site = json.loads((ROOT / "data/site.json").read_text(encoding="utf-8"))
articles = json.loads((ROOT / "data/articles.json").read_text(encoding="utf-8"))
tpl = (ROOT / "templates/base.html").read_text(encoding="utf-8")

PR_NOTE = "【PR】本サイトはプロモーションを含みます。（表記文言は要確認）"
robots_meta = "" if site["indexable"] else '<meta name="robots" content="noindex,nofollow">'

def render(title, body):
    return (tpl.replace("{{ROBOTS_META}}", robots_meta)
               .replace("{{TITLE}}", html.escape(title))
               .replace("{{SITE_NAME}}", html.escape(site["site_name"]))
               .replace("{{PR_NOTE}}", PR_NOTE)
               .replace("{{BODY}}", body))

# 固定ページ（本文は規約チェック後に記入。いまは枠のみ）
PAGES = {
    "about": ("運営者情報", "<h1>運営者情報</h1><p>（要記入: 運営者名・連絡先・運営目的。特商法の該当有無は要確認）</p>"),
    "privacy": ("プライバシーポリシー", "<h1>プライバシーポリシー</h1><p>（要記入: 取得情報・GA4・Cookie・外部送信規律。要確認）</p>"),
    "disclosure": ("広告表記について", "<h1>広告表記について</h1><p>（要記入: アフィリエイト利用の説明。Amazon・楽天・ASP各社の表記は規約確認後）</p>"),
    "contact": ("お問い合わせ", "<h1>お問い合わせ</h1><p>（要記入: 窓口は未決定）</p>"),
}
for slug, (title, body) in PAGES.items():
    (ROOT / f"{slug}.html").write_text(render(title, body), encoding="utf-8")

# トップ（公開済み記事の一覧）
pub = sorted([a for a in articles if a.get("published")], key=lambda a: a.get("date", ""), reverse=True)
items = "\n".join(f'<li><a href="/articles/{html.escape(a["slug"])}">{html.escape(a["title"])}</a> <small>{html.escape(a.get("date",""))}</small></li>' for a in pub)
body = "<h1>" + html.escape(site["site_name"]) + "</h1>\n" + (f"<ul>\n{items}\n</ul>" if pub else "<p>準備中です。</p>")
(ROOT / "index.html").write_text(render(site["site_name"], body), encoding="utf-8")

# sitemap / robots
base = site["base_url"].rstrip("/")
urls = [base + "/"] + [f"{base}/{s}" for s in PAGES] + [f'{base}/articles/{a["slug"]}' for a in pub]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
sm += "".join(f"  <url><loc>{html.escape(u)}</loc></url>\n" for u in urls) + "</urlset>\n"
(ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
robots = "User-agent: *\nAllow: /\n" if site["indexable"] else "User-agent: *\nDisallow: /\n"
robots += f"Sitemap: {base}/sitemap.xml\n"
(ROOT / "robots.txt").write_text(robots, encoding="utf-8")
print("built:", len(pub), "articles")
