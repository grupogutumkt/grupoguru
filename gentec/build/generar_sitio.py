# -*- coding: utf-8 -*-
"""Genera los archivos de importación de GENTEC México:

  wordpress-import/gentec-paginas-blog.WordPress.xml   páginas ES/EN (Elementor) + blog + Rank Math
  wordpress-import/gentec-catalogo.WordPress.xml       líneas/categorías (linea_producto) + 510 fichas de producto ES/EN
  elementor-templates/*.json                           cada página como plantilla de Elementor
  seo/mapa-seo.csv                                     títulos, descripciones y keywords de todo el sitio

Uso:  python3 build/catalogo.py && python3 build/generar_sitio.py
"""
import csv
import json
import os
from datetime import datetime, timedelta

from elementor import mark_inner, to_fallback_html
from paginas import PAGES, SLUGS, U
from contenido_blog import CATEGORIAS, POSTS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://gentec.mx"
ELEMENTOR_VERSION = "3.25.0"
AUTHOR = "gentec"
CAT = json.load(open(os.path.join(HERE, "data", "catalogo.json"), encoding="utf-8"))


def cdata(s):
    return "<![CDATA[" + str(s).replace("]]>", "]]]]><![CDATA[>") + "]]>"


def php_ser_list(items):
    out = "a:%d:{" % len(items)
    for i, it in enumerate(items):
        out += 'i:%d;s:%d:"%s";' % (i, len(it.encode("utf-8")), it)
    return out + "}"


def meta(k, v):
    return "\t\t<wp:postmeta>\n\t\t\t<wp:meta_key>%s</wp:meta_key>\n\t\t\t<wp:meta_value>%s</wp:meta_value>\n\t\t</wp:postmeta>\n" % (cdata(k), cdata(v))


def termmeta(k, v):
    return "\t\t<wp:termmeta>\n\t\t\t<wp:meta_key>%s</wp:meta_key>\n\t\t\t<wp:meta_value>%s</wp:meta_value>\n\t\t</wp:termmeta>\n" % (cdata(k), cdata(v))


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
    x += "\t\t<pubDate>%s</pubDate>\n" % dt.strftime("%a, %d %b %Y %H:%M:%S +0000")
    x += "\t\t<dc:creator>%s</dc:creator>\n" % cdata(AUTHOR)
    x += '\t\t<guid isPermaLink="false">%s/?p=%d</guid>\n' % (SITE, pid)
    x += "\t\t<description></description>\n"
    x += "\t\t<content:encoded>%s</content:encoded>\n" % cdata(content)
    x += "\t\t<excerpt:encoded>%s</excerpt:encoded>\n" % cdata(excerpt)
    x += "\t\t<wp:post_id>%d</wp:post_id>\n" % pid
    for tag in ("post_date", "post_date_gmt", "post_modified", "post_modified_gmt"):
        x += "\t\t<wp:%s>%s</wp:%s>\n" % (tag, cdata(date), tag)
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


def wxr(title, desc, body):
    now = datetime(2026, 12, 8).strftime("%a, %d %b %Y %H:%M:%S +0000")
    return (
        '<?xml version="1.0" encoding="UTF-8" ?>\n'
        "<!-- GENTEC México · %s -->\n" % title +
        "<!-- Importar en: Herramientas > Importar > WordPress. Después: Apariencia > GENTEC: Configuración. -->\n"
        '<rss version="2.0"\n\txmlns:excerpt="http://wordpress.org/export/1.2/excerpt/"\n'
        '\txmlns:content="http://purl.org/rss/1.0/modules/content/"\n\txmlns:wfw="http://wellformedweb.org/CommentAPI/"\n'
        '\txmlns:dc="http://purl.org/dc/elements/1.1/"\n\txmlns:wp="http://wordpress.org/export/1.2/"\n>\n'
        "<channel>\n"
        "\t<title>GENTEC México</title>\n"
        "\t<link>%s</link>\n" % SITE +
        "\t<description>%s</description>\n" % desc +
        "\t<pubDate>%s</pubDate>\n" % now +
        "\t<language>es-MX</language>\n"
        "\t<wp:wxr_version>1.2</wp:wxr_version>\n"
        "\t<wp:base_site_url>%s</wp:base_site_url>\n" % SITE +
        "\t<wp:base_blog_url>%s</wp:base_blog_url>\n" % SITE +
        "\t<wp:author><wp:author_id>1</wp:author_id><wp:author_login>%s</wp:author_login><wp:author_email>%s</wp:author_email>"
        "<wp:author_display_name>%s</wp:author_display_name><wp:author_first_name>%s</wp:author_first_name>"
        "<wp:author_last_name>%s</wp:author_last_name></wp:author>\n" % (cdata(AUTHOR), cdata("contacto@specialgasaccesories.com"),
                                                                         cdata("GENTEC México"), cdata("GENTEC"), cdata("México")) +
        body +
        "</channel>\n</rss>\n"
    )


def paginas_y_blog(seo_rows):
    items, terms_xml = [], ""
    pid, tid = 1000, 50
    cat_slug = {}
    for grp, es, en in CATEGORIAS:
        for lang, (name, slug) in (("es", es), ("en", en)):
            tid += 1
            cat_slug[(grp, lang)] = (name, slug)
            terms_xml += (
                "\t<wp:category>\n\t\t<wp:term_id>%d</wp:term_id>\n\t\t<wp:category_nicename>%s</wp:category_nicename>\n"
                "\t\t<wp:category_parent></wp:category_parent>\n\t\t<wp:cat_name>%s</wp:cat_name>\n" % (tid, cdata(slug), cdata(name))
                + termmeta("_gtc_lang", lang) + termmeta("_gtc_group", "cat-" + grp) + "\t</wp:category>\n"
            )

    for order, builder in enumerate(PAGES):
        for lang in ("es", "en"):
            pid += 1
            d = builder(lang)
            els = mark_inner(d["elements"])
            data = elementor_json(els)
            slug = SLUGS[d["group"]][0 if lang == "es" else 1]
            metas = [
                ("_gtc_group", d["group"]), ("_gtc_lang", lang),
                ("_wp_page_template", "elementor_header_footer"),
                ("_elementor_edit_mode", "builder"), ("_elementor_template_type", "wp-page"),
                ("_elementor_version", ELEMENTOR_VERSION), ("_elementor_pro_version", ELEMENTOR_VERSION),
                ("_elementor_data", data),
                ("_elementor_page_settings", 'a:1:{s:10:"hide_title";s:3:"yes";}'),
            ]
            if d.get("featured"):
                metas.append(("_gtc_featured", d["featured"]))
            if d.get("faq"):
                metas.append(("_gtc_faq", json.dumps([{"q": q, "a": a} for q, a in d["faq"]], ensure_ascii=False)))
            metas += rank_math_meta(d)
            items.append(item(pid, d["title"], slug, "page", to_fallback_html(els), d["rm_desc"],
                              "2026-12-01 09:%02d:00" % order, metas, order=order, link=U(d["group"], lang)))
            seo_rows.append([lang.upper(), "Página", d["title"], SITE + U(d["group"], lang), d["rm_title"], len(d["rm_title"]),
                             d["rm_desc"], len(d["rm_desc"]), d.get("kw", "")])
            tpl = {"version": "0.4", "title": "GENTEC · %s (%s)" % (d["title"], lang.upper()), "type": "page",
                   "content": els, "page_settings": {"hide_title": "yes"}}
            fname = "%02d-%s-%s.json" % (order + 1, SLUGS[d["group"]][0], lang)
            with open(os.path.join(ROOT, "elementor-templates", fname), "w", encoding="utf-8") as f:
                json.dump(tpl, f, ensure_ascii=False, indent=1)

    for p in POSTS:
        for lang in ("es", "en"):
            pid += 1
            d = dict(p[lang])
            d["pillar"] = p.get("pillar")
            name, cslug = cat_slug[(p["cat"], lang)]
            cats = '\t\t<category domain="category" nicename="%s">%s</category>\n' % (cslug, cdata(name))
            metas = [("_gtc_group", p["group"]), ("_gtc_lang", lang), ("_gtc_featured", p["featured"])]
            metas += rank_math_meta(d) + [("rank_math_rich_snippet", "article"), ("rank_math_snippet_article_type", "BlogPosting")]
            link = ("/" if lang == "es" else "/en/") + d["slug"] + "/"
            items.append(item(pid, d["title"], d["slug"], "post", d["content"].strip(), d["excerpt"], p["date"], metas, cats, link=link))
            seo_rows.append([lang.upper(), "Entrada", d["title"], SITE + link, d["rm_title"], len(d["rm_title"]),
                             d["rm_desc"], len(d["rm_desc"]), d["kw"]])

    body = terms_xml + "\t<generator>https://wordpress.org/?v=6.7</generator>\n" + "".join(items)
    out = os.path.join(ROOT, "wordpress-import", "gentec-paginas-blog.WordPress.xml")
    open(out, "w", encoding="utf-8").write(wxr("Páginas ES/EN para Elementor + blog + Rank Math",
                                               "Equipos para gases medicinales, industriales, especiales y criogenia", body))
    return out, len(items)


def catalogo(seo_rows):
    lines = {L["group"]: L for L in CAT["lines"]}
    terms_xml, items = "", []
    tid, pid = 500, 5000
    term_slug = {}  # (key, lang) -> (slug, name, full path)

    for L in CAT["lines"]:
        for lang in ("es", "en"):
            tid += 1
            t = L[lang]
            term_slug[(L["group"], lang)] = (t["slug"], t["name"], t["slug"])
            terms_xml += (
                "\t<wp:term>\n\t\t<wp:term_id>%d</wp:term_id>\n\t\t<wp:term_taxonomy>%s</wp:term_taxonomy>\n"
                "\t\t<wp:term_slug>%s</wp:term_slug>\n\t\t<wp:term_parent></wp:term_parent>\n"
                "\t\t<wp:term_name>%s</wp:term_name>\n\t\t<wp:term_description>%s</wp:term_description>\n"
                % (tid, cdata("linea_producto"), cdata(t["slug"]), cdata(t["name"]), cdata(t["desc"]))
                + termmeta("_gtc_lang", lang) + termmeta("_gtc_group", L["group"]) + termmeta("_gtc_order", L["order"])
                + termmeta("_gtc_hero", L["hero"]) + termmeta("_gtc_kw", t["kw"])
                + termmeta("rank_math_title", "%s | %s" % (t["name"], "GENTEC México"))
                + termmeta("rank_math_description", t["desc"][:158].rsplit(" ", 1)[0] + "…" if len(t["desc"]) > 158 else t["desc"])
                + termmeta("rank_math_focus_keyword", t["kw"])
                + "\t</wp:term>\n"
            )
            url = ("/" if lang == "es" else "/en/") + "catalogo/" + t["slug"] + "/"
            seo_rows.append([lang.upper(), "Línea", t["name"], SITE + url, "%s | GENTEC México" % t["name"], len(t["name"]) + 17,
                             t["desc"][:158], min(len(t["desc"]), 158), t["kw"]])

    for c in CAT["cats"]:
        for lang in ("es", "en"):
            tid += 1
            t = c[lang]
            parent_slug = lines[c["group"]][lang]["slug"]
            term_slug[(c["key"], lang)] = (t["slug"], t["name"], parent_slug + "/" + t["slug"])
            desc = t["desc"]
            rm_desc = desc if len(desc) <= 158 else desc[:157].rsplit(" ", 1)[0] + "…"
            rm_title = "%s | GENTEC México" % t["name"]
            if len(rm_title) > 60:
                rm_title = "%s | GENTEC" % t["name"]
            terms_xml += (
                "\t<wp:term>\n\t\t<wp:term_id>%d</wp:term_id>\n\t\t<wp:term_taxonomy>%s</wp:term_taxonomy>\n"
                "\t\t<wp:term_slug>%s</wp:term_slug>\n\t\t<wp:term_parent>%s</wp:term_parent>\n"
                "\t\t<wp:term_name>%s</wp:term_name>\n\t\t<wp:term_description>%s</wp:term_description>\n"
                % (tid, cdata("linea_producto"), cdata(t["slug"]), cdata(parent_slug), cdata(t["name"]), cdata(desc))
                + termmeta("_gtc_lang", lang) + termmeta("_gtc_group", c["key"]) + termmeta("_gtc_order", c["order"])
                + termmeta("_gtc_thumb", c["thumb"]) + termmeta("_gtc_hero", lines[c["group"]]["hero"])
                + termmeta("_gtc_bullets", "\n".join(t["bullets"])) + termmeta("_gtc_kw", t["kw"])
                + termmeta("rank_math_title", rm_title) + termmeta("rank_math_description", rm_desc)
                + termmeta("rank_math_focus_keyword", t["kw"])
                + "\t</wp:term>\n"
            )
            url = ("/" if lang == "es" else "/en/") + "catalogo/" + parent_slug + "/" + t["slug"] + "/"
            seo_rows.append([lang.upper(), "Categoría", t["name"], SITE + url, rm_title, len(rm_title), rm_desc, len(rm_desc), t["kw"]])

    base = datetime(2026, 12, 2, 8, 0, 0)
    for n, (slug, p) in enumerate(CAT["products"].items()):
        for lang in ("es", "en"):
            pid += 1
            d = p[lang]
            pslug = slug if lang == "es" else d["slug"]
            cats = ""
            for k in p["cats"]:
                s, name, _ = term_slug[(k, lang)]
                cats += '\t\t<category domain="linea_producto" nicename="%s">%s</category>\n' % (s, cdata(name))
            metas = [
                ("_gtc_lang", lang), ("_gtc_group", "prod-" + slug),
                ("_gtc_marca", p["brand"]), ("_gtc_modelo", p["model"]),
                ("_gtc_opciones", "\n".join(d["options"])),
                ("_gtc_opciones_label", d["options_label"]),
                ("_gtc_featured", p["featured"]),
                ("_gtc_gallery_src", "\n".join(p["image_urls"][1:9])),
                ("_gtc_destacado", "1" if p.get("featured_flag") else "0"),
                ("rank_math_title", d["seo_title"]), ("rank_math_description", d["seo_desc"]),
                ("rank_math_focus_keyword", d["kw"]), ("rank_math_robots", php_ser_list(["index"])),
                ("rank_math_facebook_title", d["seo_title"]), ("rank_math_facebook_description", d["seo_desc"]),
                ("rank_math_twitter_use_facebook", "on"),
            ]
            date = (base + timedelta(minutes=n)).strftime("%Y-%m-%d %H:%M:%S")
            link = ("/" if lang == "es" else "/en/") + "producto/" + pslug + "/"
            items.append(item(pid, d["name"], pslug, "producto", d["content"], d["excerpt"], date, metas, cats, order=n, link=link))
            seo_rows.append([lang.upper(), "Producto", d["name"], SITE + link, d["seo_title"], len(d["seo_title"]),
                             d["seo_desc"], len(d["seo_desc"]), d["kw"]])

    body = terms_xml + "\t<generator>https://wordpress.org/?v=6.7</generator>\n" + "".join(items)
    out = os.path.join(ROOT, "wordpress-import", "gentec-catalogo.WordPress.xml")
    open(out, "w", encoding="utf-8").write(wxr("Catálogo de productos ES/EN (CPT producto + taxonomía linea_producto)",
                                               "Catálogo GENTEC® en México", body))
    return out, len(items)


def main():
    for d in ("wordpress-import", "elementor-templates", "seo"):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    seo_rows = []
    a = paginas_y_blog(seo_rows)
    b = catalogo(seo_rows)
    with open(os.path.join(ROOT, "seo", "mapa-seo.csv"), "w", encoding="utf-8-sig", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["Idioma", "Tipo", "Título", "URL", "SEO Title (Rank Math)", "Largo", "Meta description", "Largo", "Focus keywords"])
        wr.writerows(seo_rows)
    print("XML:", a, "| items:", a[1] if False else "")
    print(a)
    print(b)
    long_titles = [r for r in seo_rows if r[5] > 65 and r[1] != "Producto"]
    long_desc = [r for r in seo_rows if r[7] > 160]
    print("Títulos > 65 (sin productos):", [(r[0], r[4], r[5]) for r in long_titles])
    print("Descripciones > 160:", [(r[0], r[2], r[7]) for r in long_desc])


if __name__ == "__main__":
    main()
