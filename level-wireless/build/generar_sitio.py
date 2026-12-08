# -*- coding: utf-8 -*-
"""Genera:
  - wordpress-import/level-wireless.WordPress.xml  (páginas con Elementor + blog + metadatos Rank Math)
  - elementor-templates/*.json                     (cada página como plantilla de Elementor)
  - seo/mapa-seo.csv                               (títulos, descripciones y keywords)

Uso:  python3 build/generar_sitio.py
"""
import csv
import json
import os
from datetime import datetime

from elementor import mark_inner, to_fallback_html
from paginas import PAGES, SLUGS, U
from contenido_blog import CATEGORIAS, POSTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://levelwireless.mx"
ELEMENTOR_VERSION = "3.25.0"
AUTHOR = "levelwireless"


def cdata(s):
    return "<![CDATA[" + s.replace("]]>", "]]]]><![CDATA[>") + "]]>"


def php_ser_list(items):
    out = "a:%d:{" % len(items)
    for i, it in enumerate(items):
        out += 'i:%d;s:%d:"%s";' % (i, len(it.encode("utf-8")), it)
    return out + "}"


def meta(k, v):
    return "\t\t<wp:postmeta>\n\t\t\t<wp:meta_key>%s</wp:meta_key>\n\t\t\t<wp:meta_value>%s</wp:meta_value>\n\t\t</wp:postmeta>\n" % (cdata(k), cdata(str(v)))


def safe_json(obj, what):
    """JSON sin barras invertidas: el importador de WordPress aplica wp_unslash y las rompería."""
    data = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    if "\\" in data:
        i = data.index("\\")
        raise SystemExit("%s con barra invertida cerca de: %s" % (what, data[max(0, i - 80):i + 40]))
    json.loads(data)
    return data


def item(pid, title, slug, ptype, content, excerpt, date, metas, cats="", order=0, link=""):
    dt = datetime.strptime(date, "%Y-%m-%d %H:%M:%S")
    x = "\t<item>\n"
    x += "\t\t<title>%s</title>\n" % cdata(title)
    x += "\t\t<link>%s</link>\n" % (SITE + link)
    x += "\t\t<pubDate>%s</pubDate>\n" % dt.strftime("%a, %d %b %Y %H:%M:%S +0000")
    x += "\t\t<dc:creator>%s</dc:creator>\n" % cdata(AUTHOR)
    x += '\t\t<guid isPermaLink="false">%s/?p=%d</guid>\n' % (SITE, pid)
    x += "\t\t<description></description>\n"
    x += "\t\t<content:encoded>%s</content:encoded>\n" % cdata(content)
    x += "\t\t<excerpt:encoded>%s</excerpt:encoded>\n" % cdata(excerpt)
    x += "\t\t<wp:post_id>%d</wp:post_id>\n" % pid
    for k in ("post_date", "post_date_gmt", "post_modified", "post_modified_gmt"):
        x += "\t\t<wp:%s>%s</wp:%s>\n" % (k, cdata(date), k)
    x += "\t\t<wp:comment_status>%s</wp:comment_status>\n" % cdata("closed")
    x += "\t\t<wp:ping_status>%s</wp:ping_status>\n" % cdata("closed")
    x += "\t\t<wp:post_name>%s</wp:post_name>\n" % cdata(slug)
    x += "\t\t<wp:status>%s</wp:status>\n" % cdata("publish")
    x += "\t\t<wp:post_parent>0</wp:post_parent>\n"
    x += "\t\t<wp:menu_order>%d</wp:menu_order>\n" % order
    x += "\t\t<wp:post_type>%s</wp:post_type>\n" % cdata(ptype)
    x += "\t\t<wp:post_password>%s</wp:post_password>\n" % cdata("")
    x += "\t\t<wp:is_sticky>0</wp:is_sticky>\n"
    x += cats
    for k, v in metas:
        x += meta(k, v)
    x += "\t</item>\n"
    return x


def rank_math_meta(d):
    m = [
        ("rank_math_title", d["rm_title"]),
        ("rank_math_description", d["rm_desc"]),
        ("rank_math_robots", php_ser_list(["index"])),
        ("rank_math_facebook_title", d["rm_title"]),
        ("rank_math_facebook_description", d["rm_desc"]),
        ("rank_math_twitter_use_facebook", "on"),
    ]
    if d.get("kw"):
        m.append(("rank_math_focus_keyword", d["kw"]))
    if d.get("pillar"):
        m.append(("rank_math_pillar_content", "on"))
    return m


def main():
    for sub in ("wordpress-import", "elementor-templates", "seo"):
        os.makedirs(os.path.join(ROOT, sub), exist_ok=True)

    items, seo_rows = [], []
    pid, tid = 1000, 50
    terms_xml = ""

    cat_name = {}
    for slug, name in CATEGORIAS:
        tid += 1
        cat_name[slug] = name
        terms_xml += (
            "\t<wp:category>\n\t\t<wp:term_id>%d</wp:term_id>\n\t\t<wp:category_nicename>%s</wp:category_nicename>\n"
            "\t\t<wp:category_parent></wp:category_parent>\n\t\t<wp:cat_name>%s</wp:cat_name>\n\t</wp:category>\n"
            % (tid, cdata(slug), cdata(name))
        )

    # ------------------------------------------------ páginas
    for order, builder in enumerate(PAGES):
        pid += 1
        d = builder()
        els = mark_inner(d["elements"])
        data = safe_json(els, "JSON de Elementor (%s)" % d["group"])
        metas = [
            ("_lvw_group", d["group"]),
            ("_wp_page_template", "elementor_header_footer"),
            ("_elementor_edit_mode", "builder"),
            ("_elementor_template_type", "wp-page"),
            ("_elementor_version", ELEMENTOR_VERSION),
            ("_elementor_pro_version", ELEMENTOR_VERSION),
            ("_elementor_data", data),
            ("_elementor_page_settings", 'a:1:{s:10:"hide_title";s:3:"yes";}'),
        ]
        if d.get("featured"):
            metas.append(("_lvw_featured", d["featured"]))
        if d.get("faq"):
            metas.append(("_lvw_faq", safe_json([{"q": q, "a": a} for q, a in d["faq"]], "FAQ " + d["group"])))
        if d.get("service"):
            metas.append(("_lvw_service", safe_json(d["service"], "Service " + d["group"])))
        metas += rank_math_meta(d)
        items.append(item(pid, d["title"], SLUGS[d["group"]], "page", to_fallback_html(els), d["rm_desc"],
                          "2026-12-01 09:%02d:00" % order, metas, order=order, link=U(d["group"])))
        seo_rows.append(["Página", d["title"], SITE + U(d["group"]), d["rm_title"], len(d["rm_title"]),
                         d["rm_desc"], len(d["rm_desc"]), d.get("kw", "")])
        tpl = {"version": "0.4", "title": d["title"], "type": "page", "content": els, "page_settings": {"hide_title": "yes"}}
        with open(os.path.join(ROOT, "elementor-templates", "%02d-%s.json" % (order + 1, SLUGS[d["group"]])), "w", encoding="utf-8") as f:
            json.dump(tpl, f, ensure_ascii=False, indent=1)

    # ------------------------------------------------ entradas del blog
    for p in POSTS:
        pid += 1
        cats = '\t\t<category domain="category" nicename="%s">%s</category>\n' % (p["cat"], cdata(cat_name[p["cat"]]))
        metas = [("_lvw_featured", p["featured"])] + rank_math_meta(p) + [
            ("rank_math_rich_snippet", "article"), ("rank_math_snippet_article_type", "BlogPosting")]
        content = "\n".join(l for l in p["content"].strip().splitlines() if l.strip())
        items.append(item(pid, p["title"], p["slug"], "post", content, p["excerpt"], p["date"], metas, cats,
                          link="/" + p["slug"] + "/"))
        seo_rows.append(["Entrada", p["title"], SITE + "/" + p["slug"] + "/", p["rm_title"], len(p["rm_title"]),
                         p["rm_desc"], len(p["rm_desc"]), p["kw"]])

    now = datetime(2026, 12, 1).strftime("%a, %d %b %Y %H:%M:%S +0000")
    xml = (
        '<?xml version="1.0" encoding="UTF-8" ?>\n'
        "<!-- Level Wireless: páginas para Elementor + blog + metadatos Rank Math. -->\n"
        "<!-- Importar en: Herramientas > Importar > WordPress. Después: Apariencia > Level Wireless: Configuración. -->\n"
        '<rss version="2.0"\n\txmlns:excerpt="http://wordpress.org/export/1.2/excerpt/"\n'
        '\txmlns:content="http://purl.org/rss/1.0/modules/content/"\n\txmlns:wfw="http://wellformedweb.org/CommentAPI/"\n'
        '\txmlns:dc="http://purl.org/dc/elements/1.1/"\n\txmlns:wp="http://wordpress.org/export/1.2/"\n>\n'
        "<channel>\n"
        "\t<title>Level Wireless</title>\n"
        "\t<link>%s</link>\n" % SITE +
        "\t<description>Internet dedicado, fibra óptica, microondas, satelital y telefonía IP para empresas en Tijuana y todo México</description>\n"
        "\t<pubDate>%s</pubDate>\n" % now +
        "\t<language>es-MX</language>\n"
        "\t<wp:wxr_version>1.2</wp:wxr_version>\n"
        "\t<wp:base_site_url>%s</wp:base_site_url>\n" % SITE +
        "\t<wp:base_blog_url>%s</wp:base_blog_url>\n" % SITE +
        "\t<wp:author><wp:author_id>1</wp:author_id><wp:author_login>%s</wp:author_login><wp:author_email>%s</wp:author_email>"
        "<wp:author_display_name>%s</wp:author_display_name><wp:author_first_name>%s</wp:author_first_name>"
        "<wp:author_last_name>%s</wp:author_last_name></wp:author>\n" % (
            cdata(AUTHOR), cdata("info@levelwireless.mx"), cdata("Level Wireless"), cdata("Level"), cdata("Wireless")) +
        terms_xml +
        "\t<generator>https://wordpress.org/?v=6.7</generator>\n" +
        "".join(items) +
        "</channel>\n</rss>\n"
    )
    out = os.path.join(ROOT, "wordpress-import", "level-wireless.WordPress.xml")
    with open(out, "w", encoding="utf-8") as f:
        f.write(xml)

    with open(os.path.join(ROOT, "seo", "mapa-seo.csv"), "w", encoding="utf-8-sig", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["Tipo", "Título", "URL", "SEO Title (Rank Math)", "Largo", "Meta description", "Largo", "Focus keywords"])
        wr.writerows(seo_rows)

    print("XML:", out, "| items:", len(items))
    print("Títulos > 65:", [(r[3], r[4]) for r in seo_rows if r[4] > 65])
    print("Descripciones > 160:", [(r[1], r[6]) for r in seo_rows if r[6] > 160])
    print("Descripciones < 110:", [(r[1], r[6]) for r in seo_rows if r[6] < 110])


if __name__ == "__main__":
    main()
