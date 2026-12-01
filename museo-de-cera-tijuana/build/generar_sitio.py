# -*- coding: utf-8 -*-
"""Genera:
  - wordpress-import/museo-de-cera-tijuana.WordPress.xml  (páginas ES/EN con Elementor + blog + Rank Math)
  - elementor-templates/*.json                             (cada página como plantilla de Elementor)
  - seo/mapa-seo.csv                                       (títulos, descripciones y keywords)

Uso:  python3 build/generar_sitio.py
"""
import csv
import json
import os
from datetime import datetime
from email.utils import format_datetime

from elementor import mark_inner, to_fallback_html
from paginas import PAGES, SLUGS, U
from contenido_blog import CATEGORIAS, POSTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://museodeceratijuana.com"
ELEMENTOR_VERSION = "3.25.0"
AUTHOR = "museo"


def cdata(s):
    return "<![CDATA[" + s.replace("]]>", "]]]]><![CDATA[>") + "]]>"


def php_ser_list(items):
    """Serializa una lista de strings al formato de PHP serialize()."""
    out = "a:%d:{" % len(items)
    for i, it in enumerate(items):
        b = it.encode("utf-8")
        out += "i:%d;s:%d:\"%s\";" % (i, len(b), it)
    return out + "}"


def meta(k, v):
    return "\t\t<wp:postmeta>\n\t\t\t<wp:meta_key>%s</wp:meta_key>\n\t\t\t<wp:meta_value>%s</wp:meta_value>\n\t\t</wp:postmeta>\n" % (cdata(k), cdata(str(v)))


def elementor_json(elements):
    data = json.dumps(elements, ensure_ascii=False, separators=(",", ":"))
    if "\\" in data:
        i = data.index("\\")
        raise SystemExit("JSON de Elementor con barra invertida cerca de: " + data[max(0, i - 80):i + 40])
    json.loads(data)
    return data


def item(pid, title, slug, ptype, content, excerpt, date, metas, cats="", parent=0, order=0, link=""):
    dt = datetime.strptime(date, "%Y-%m-%d %H:%M:%S")
    x = "\t<item>\n"
    x += "\t\t<title>%s</title>\n" % cdata(title)
    x += "\t\t<link>%s</link>\n" % (SITE + link)
    x += "\t\t<pubDate>%s</pubDate>\n" % format_datetime(dt.replace(tzinfo=None), usegmt=False) if False else "\t\t<pubDate>%s</pubDate>\n" % dt.strftime("%a, %d %b %Y %H:%M:%S +0000")
    x += "\t\t<dc:creator>%s</dc:creator>\n" % cdata(AUTHOR)
    x += "\t\t<guid isPermaLink=\"false\">%s/?p=%d</guid>\n" % (SITE, pid)
    x += "\t\t<description></description>\n"
    x += "\t\t<content:encoded>%s</content:encoded>\n" % cdata(content)
    x += "\t\t<excerpt:encoded>%s</excerpt:encoded>\n" % cdata(excerpt)
    x += "\t\t<wp:post_id>%d</wp:post_id>\n" % pid
    x += "\t\t<wp:post_date>%s</wp:post_date>\n" % cdata(date)
    x += "\t\t<wp:post_date_gmt>%s</wp:post_date_gmt>\n" % cdata(date)
    x += "\t\t<wp:post_modified>%s</wp:post_modified>\n" % cdata(date)
    x += "\t\t<wp:post_modified_gmt>%s</wp:post_modified_gmt>\n" % cdata(date)
    x += "\t\t<wp:comment_status>%s</wp:comment_status>\n" % cdata("closed")
    x += "\t\t<wp:ping_status>%s</wp:ping_status>\n" % cdata("closed")
    x += "\t\t<wp:post_name>%s</wp:post_name>\n" % cdata(slug)
    x += "\t\t<wp:status>%s</wp:status>\n" % cdata("publish")
    x += "\t\t<wp:post_parent>%d</wp:post_parent>\n" % parent
    x += "\t\t<wp:menu_order>%d</wp:menu_order>\n" % order
    x += "\t\t<wp:post_type>%s</wp:post_type>\n" % cdata(ptype)
    x += "\t\t<wp:post_password>%s</wp:post_password>\n" % cdata("")
    x += "\t\t<wp:is_sticky>0</wp:is_sticky>\n"
    x += cats
    for k, v in metas:
        x += meta(k, v)
    x += "\t</item>\n"
    return x


def rank_math_meta(d, lang, featured=""):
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
    os.makedirs(os.path.join(ROOT, "wordpress-import"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "elementor-templates"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "seo"), exist_ok=True)

    items = []
    seo_rows = []
    pid = 1000
    tid = 50
    terms_xml = ""

    # ------------------------------------------------ categorías (ES/EN)
    cat_slug = {}
    for grp, es, en in CATEGORIAS:
        for lang, (name, slug) in (("es", es), ("en", en)):
            tid += 1
            cat_slug[(grp, lang)] = (name, slug)
            terms_xml += (
                "\t<wp:category>\n\t\t<wp:term_id>%d</wp:term_id>\n\t\t<wp:category_nicename>%s</wp:category_nicename>\n"
                "\t\t<wp:category_parent></wp:category_parent>\n\t\t<wp:cat_name>%s</wp:cat_name>\n"
                "\t\t<wp:termmeta>\n\t\t\t<wp:meta_key>_mct_lang</wp:meta_key>\n\t\t\t<wp:meta_value>%s</wp:meta_value>\n\t\t</wp:termmeta>\n"
                "\t\t<wp:termmeta>\n\t\t\t<wp:meta_key>_mct_group</wp:meta_key>\n\t\t\t<wp:meta_value>%s</wp:meta_value>\n\t\t</wp:termmeta>\n"
                "\t</wp:category>\n" % (tid, cdata(slug), cdata(name), cdata(lang), cdata("cat-" + grp))
            )

    # ------------------------------------------------ páginas
    for order, builder in enumerate(PAGES):
        for lang in ("es", "en"):
            pid += 1
            d = builder(lang)
            els = mark_inner(d["elements"])
            data = elementor_json(els)
            slug = SLUGS[d["group"]][0 if lang == "es" else 1]
            metas = [
                ("_mct_group", d["group"]),
                ("_mct_lang", lang),
                ("_wp_page_template", "elementor_header_footer"),
                ("_elementor_edit_mode", "builder"),
                ("_elementor_template_type", "wp-page"),
                ("_elementor_version", ELEMENTOR_VERSION),
                ("_elementor_pro_version", ELEMENTOR_VERSION),
                ("_elementor_data", data),
                ("_elementor_page_settings", 'a:1:{s:10:"hide_title";s:3:"yes";}'),
            ]
            if d.get("featured"):
                metas.append(("_mct_featured", d["featured"]))
            if d.get("faq"):
                faq = json.dumps([{"q": q, "a": a} for q, a in d["faq"]], ensure_ascii=False)
                metas.append(("_mct_faq", faq))
            metas += rank_math_meta(d, lang)
            items.append(item(pid, d["title"], slug, "page", to_fallback_html(els), d["rm_desc"],
                              "2026-12-01 09:%02d:00" % order, metas, order=order, link=U(d["group"], lang)))
            seo_rows.append([lang.upper(), "Página", d["title"], SITE + U(d["group"], lang), d["rm_title"], len(d["rm_title"]),
                             d["rm_desc"], len(d["rm_desc"]), d.get("kw", "")])
            tpl = {"version": "0.4", "title": "%s (%s)" % (d["title"], lang.upper()), "type": "page",
                   "content": els, "page_settings": {"hide_title": "yes"}}
            fname = "%02d-%s-%s.json" % (order + 1, SLUGS[d["group"]][0], lang)
            with open(os.path.join(ROOT, "elementor-templates", fname), "w", encoding="utf-8") as f:
                json.dump(tpl, f, ensure_ascii=False, indent=1)

    # ------------------------------------------------ entradas del blog
    for p in POSTS:
        for lang in ("es", "en"):
            pid += 1
            d = p[lang]
            name, cslug = cat_slug[(p["cat"], lang)]
            cats = "\t\t<category domain=\"category\" nicename=\"%s\">%s</category>\n" % (cslug, cdata(name))
            metas = [
                ("_mct_group", p["group"]),
                ("_mct_lang", lang),
                ("_mct_featured", p["featured"]),
            ] + rank_math_meta(d, lang) + [("rank_math_rich_snippet", "article"), ("rank_math_snippet_article_type", "BlogPosting")]
            content = d["content"].strip()
            items.append(item(pid, d["title"], d["slug"], "post", content, d["excerpt"], p["date"], metas, cats,
                              link=("/" if lang == "es" else "/en/") + d["slug"] + "/"))
            seo_rows.append([lang.upper(), "Entrada", d["title"], SITE + ("/" if lang == "es" else "/en/") + d["slug"] + "/",
                             d["rm_title"], len(d["rm_title"]), d["rm_desc"], len(d["rm_desc"]), d["kw"]])

    now = datetime(2026, 12, 1).strftime("%a, %d %b %Y %H:%M:%S +0000")
    xml = (
        '<?xml version="1.0" encoding="UTF-8" ?>\n'
        "<!-- Museo de Cera Tijuana: páginas ES/EN para Elementor + blog + metadatos Rank Math. -->\n"
        "<!-- Importar en: Herramientas > Importar > WordPress. Después: Apariencia > Museo de Cera: Configuración. -->\n"
        '<rss version="2.0"\n\txmlns:excerpt="http://wordpress.org/export/1.2/excerpt/"\n'
        '\txmlns:content="http://purl.org/rss/1.0/modules/content/"\n\txmlns:wfw="http://wellformedweb.org/CommentAPI/"\n'
        '\txmlns:dc="http://purl.org/dc/elements/1.1/"\n\txmlns:wp="http://wordpress.org/export/1.2/"\n>\n'
        "<channel>\n"
        "\t<title>Museo de Cera de Tijuana</title>\n"
        "\t<link>%s</link>\n" % SITE +
        "\t<description>Más de 80 figuras de cera de personajes históricos y leyendas desde 1993</description>\n"
        "\t<pubDate>%s</pubDate>\n" % now +
        "\t<language>es-MX</language>\n"
        "\t<wp:wxr_version>1.2</wp:wxr_version>\n"
        "\t<wp:base_site_url>%s</wp:base_site_url>\n" % SITE +
        "\t<wp:base_blog_url>%s</wp:base_blog_url>\n" % SITE +
        "\t<wp:author><wp:author_id>1</wp:author_id><wp:author_login>%s</wp:author_login><wp:author_email>%s</wp:author_email>"
        "<wp:author_display_name>%s</wp:author_display_name><wp:author_first_name>%s</wp:author_first_name>"
        "<wp:author_last_name>%s</wp:author_last_name></wp:author>\n" % (cdata(AUTHOR), cdata("info@museodeceratijuana.com"),
                                                                         cdata("Museo de Cera de Tijuana"), cdata("Museo de Cera"), cdata("Tijuana")) +
        terms_xml +
        "\t<generator>https://wordpress.org/?v=6.7</generator>\n" +
        "".join(items) +
        "</channel>\n</rss>\n"
    )
    out = os.path.join(ROOT, "wordpress-import", "museo-de-cera-tijuana.WordPress.xml")
    with open(out, "w", encoding="utf-8") as f:
        f.write(xml)

    with open(os.path.join(ROOT, "seo", "mapa-seo.csv"), "w", encoding="utf-8-sig", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["Idioma", "Tipo", "Título", "URL", "SEO Title (Rank Math)", "Largo", "Meta description", "Largo", "Focus keywords"])
        wr.writerows(seo_rows)

    print("XML:", out, "| items:", len(items))
    long_titles = [r for r in seo_rows if r[5] > 65]
    long_desc = [r for r in seo_rows if r[7] > 160]
    print("Títulos > 65 caracteres:", [(r[0], r[4], r[5]) for r in long_titles])
    print("Descripciones > 160 caracteres:", [(r[0], r[2], r[7]) for r in long_desc])


if __name__ == "__main__":
    main()
