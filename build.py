"""Build the single-file course reader from the lesson Markdown."""
import argparse
import base64
import json
import re
from pathlib import Path

import markdown
from lxml import html
from lxml.builder import E

ROOT = Path(__file__).resolve().parent
READER = ROOT / "reader"
LANGUAGES = {"bash": "Shell", "r": "R", "python": "Python", "yaml": "YAML",
             "ijm": "ImageJ macro", "text": "Text"}


def group(tag, nodes, **attributes):
    element = html.Element(tag, attrib=attributes)
    element.extend(nodes)
    return element


def markup(element):
    return html.tostring(element, encoding="unicode", method="html", with_tail=False)


def typeset_code(root):
    for pre in root.xpath(".//pre[code]"):
        code = pre.find("code")
        language = code.get("class", "").removeprefix("language-")
        label = LANGUAGES.get(language, language or "Text")
        copy = E.button("Copy", {"type": "button", "class": "copy-code only-js",
                        "aria-label": f"Copy {label} code"})
        box = E.div(copy, E.span(label, {"class": "code-label"}), {"class": "codebox"})
        pre.addprevious(box)
        box.append(pre)


def image_sources(root, notebook):
    for image in root.xpath(".//img"):
        name = image.get("src", "")
        path = (notebook / name).resolve()
        if not path.is_relative_to((notebook / "figures").resolve()):
            raise ValueError(f"Place lesson images in notebook/figures: {name}")
        mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
                ".webp": "image/webp"}[path.suffix.lower()]
        data = base64.b64encode(path.read_bytes()).decode("ascii")
        image.set("src", f"data:{mime};base64,{data}")
        image.set("class", "plate-image")


def figure_layout(number, nodes, kind, table_style):
    """Use the notebook's tables, images and code, with web controls where specified."""
    wrapper = group("div", nodes)
    widget = READER / "widgets" / f"{number}.html"
    if widget.exists() and wrapper.xpath(f'.//img[@src="figures/{number}-preview.png"]'):
        preview = wrapper.xpath(f'.//img[@src="figures/{number}-preview.png"]')[0]
        placeholder = preview.getparent() if preview.getparent().tag == "p" else preview
        placeholder.getparent().replace(placeholder, html.fragment_fromstring(widget.read_text()))
    elif kind == "flow" and wrapper.find("ol") is not None:
        steps = wrapper.find("ol")
        flow = E.div({"class": "flow", "style": f"--steps:{len(steps)}"})
        for item in steps:
            label = item.find("strong")
            if label is None:
                return wrapper
            description = item.text_content()[len(label.text_content()):].removeprefix(" — ")
            flow.append(E.div(E.b(label.text_content()), E.span(description), {"class": "step"}))
        wrapper.replace(steps, flow)
    elif kind == "pca-views":
        labels = wrapper.xpath("p[strong]")
        pictures = wrapper.xpath("p[img]")
        if len(labels) == len(pictures) and len(pictures) > 1:
            bar = E.div({"class": "seg only-js", "aria-label": "Figure overlays"})
            views = E.div(bar, {"class": "pca-views"})
            for i, (label, picture) in enumerate(zip(labels, pictures)):
                bar.append(E.button(label.text_content(), {"type": "button",
                    "class": "view-toggle", "aria-pressed": str(i == 0).lower(), "data-choice": str(i)}))
                view = E.div({"data-view": str(i)})
                if i:
                    view.set("hidden", "")
                view.append(picture.find("img"))
                views.append(view)
                label.drop_tree()
                picture.drop_tree()
            wrapper.insert(0, views)
    elif kind == "big-values" and wrapper.find("table") is not None:
        table = wrapper.find("table")
        values = E.div({"class": "big-values"})
        for row in table.xpath("tbody/tr"):
            value, label = row
            values.append(E.div(E.strong(value.text_content()), E.span(label.text_content())))
        wrapper.replace(table, values)
    elif kind == "codes":
        wrapper.set("class", "codes")
    elif kind == "prompt" and wrapper.find("blockquote") is not None:
        wrapper.find("blockquote").set("class", "prompt")

    for table in wrapper.xpath(".//table"):
        table.set("class", table_style)
        for th in table.xpath("thead/tr/th"):
            th.set("scope", "col")
        for row in table.xpath("tbody/tr"):
            row[0].tag = "th"
            row[0].set("scope", "row")
            if table_style == "heat":
                for cell in list(row)[1:]:
                    n = int(cell.text_content())
                    cell.set("class", f"h{0 if n == 0 else 1 if n < 3 else 2 if n < 6 else 3}")
        box = E.div({"class": "table-wrap", "role": "region", "aria-label": "Figure data", "tabindex": "0"})
        table.addprevious(box)
        box.append(table)
    return wrapper


def read_lesson(path, unit, number, total, targets, fig_specs):
    source = markdown.markdown(path.read_text(), extensions=["fenced_code", "tables"])
    root = html.fragment_fromstring(source, create_parent="div")
    for a in root.xpath(".//a[@href]"):
        url = a.get("href")
        if url in targets:
            a.set("href", "#" + targets[url])
        elif url.startswith(("https://", "http://")):
            a.set("rel", "noopener noreferrer")
            a.set("target", "_blank")
        elif ".md" in url:
            raise ValueError(f"{path.name}: unresolved lesson link {url}")
    nodes = list(root)
    def locate(tag, value, prefix=False):
        for i, node in enumerate(nodes):
            if node.tag == tag and (node.text_content().startswith(value) if prefix else node.text_content() == value):
                return i
        raise ValueError(f"{path.name}: missing {tag} {value!r}")
    if nodes[0].tag != "h1":
        raise ValueError(f"{path.name}: start with a level-one title")
    title = nodes[0].text_content()
    fig = locate("h2", "Figure ", True)
    cap = locate("p", "Caption · ", True)
    check = locate("h2", "Check your understanding")
    answer = locate("h3", "Answer")
    sources = locate("h2", "Course reading")
    if not (0 < fig < cap < check < answer < sources):
        raise ValueError(f"{path.name}: lesson sections are out of order")
    key = f"lesson-{number}"
    article = E.article({"class": "lesson", "id": key, "aria-labelledby": key + "-title"})
    article.append(E.div(E.span(unit, {"class": "eyebrow"}), E.span(f"Page {number} / {total}", {"class": "folio"}),
                         {"class": "lesson-meta"}))
    article.append(E.h1(title, id=key + "-title", tabindex="-1"))
    for node in nodes[1:fig]:
        node.set("class", "lead")
        article.append(node)
    label, kind, table_style = fig_specs[number]
    figure = E.figure({"class": "figure"})
    figure.append(E.div(E.span(f"Fig. {number}", {"class": "fig-id"}), E.span(label), {"class": "fig-head"}))
    figure.append(E.h3(re.sub(r"^Figure \d+ · ", "", nodes[fig].text_content())))
    figure.append(figure_layout(number, nodes[fig+1:cap], kind, table_style))
    caption = nodes[cap]
    marker = caption.find("strong")
    if marker is None:
        raise ValueError(f"{path.name}: mark the figure caption with **Caption** · ")
    tail = marker.tail or ""
    caption.remove(marker)
    caption.text = tail.removeprefix(" · ")
    caption.tag = "figcaption"
    figure.append(caption)
    article.append(figure)
    article.append(group("div", nodes[cap+1:check], **{"class": "content"}))
    quiz = group("section", nodes[check:answer], **{"class": "check", "aria-label": "Self-check"})
    solution = E.details(E.summary("Show answer"), {"class": "answer"})
    solution.extend(nodes[answer+1:sources])
    quiz.append(solution)
    article.append(quiz)
    reading = E.p(E.b("Course reading"), {"class": "sources"})
    for anchor in [a for node in nodes[sources+1:] for a in node.xpath(".//a")]:
        reading.append(anchor)
        anchor.tail = " · "
    if len(reading) < 2:
        raise ValueError(f"{path.name}: include at least one linked source")
    reading[0].tail = " "
    reading[-1].tail = ""
    article.append(reading)
    image_sources(article, path.parent)
    typeset_code(article)
    return title, article


def render(notebook):
    units = json.loads((READER / "units.json").read_text())
    specs = json.loads((READER / "figures.json").read_text())
    names = [name for unit in units for name in unit["lessons"]]
    targets = {name: "lesson-" + name[:2] for name in names}
    contents, lessons = [], []
    for unit in units:
        heading = f'Part {unit["numeral"]} · {unit["title"]}'
        listing = E.ul()
        part = E.details(E.summary(E.span(unit["numeral"], {"class": "unit-num"}), E.span(unit["title"])),
                         listing, {"class": "part"})
        if not contents:
            part.set("open", "")
        for name in unit["lessons"]:
            n = name[:2]
            title, article = read_lesson(notebook / name, heading, n, len(names), targets, specs)
            listing.append(E.li(E.a(E.span(n, {"class": "num"}), E.span(title), href="#" + targets[name])))
            lessons.append(article)
        contents.append(markup(part))
    for i, article in enumerate(lessons):
        nav = E.nav({"class": "page-footer", "aria-label": "Lesson navigation"})
        nav.append(E.a("← Previous", href="#" + lessons[i-1].get("id")) if i else E.span())
        nav.append(E.button("Mark as read", {"type": "button", "class": "mark-read only-js", "aria-pressed": "false"}))
        nav.append(E.a("Next lesson →", {"class": "next", "href": "#" + lessons[i+1].get("id")})
                   if i+1 < len(lessons) else E.a("Back to start", href="#lesson-01"))
        article.append(nav)
    template = (READER / "template.html").read_text()
    return template.replace("__BOOK_CONTENTS__", "\n".join(contents)).replace("__BOOK_LESSONS__", "\n".join(map(markup, lessons)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--notebook", type=Path, default=ROOT / "notebook")
    parser.add_argument("--output", type=Path, default=ROOT / "docs" / "index.html")
    args = parser.parse_args()
    book = render(args.notebook)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(book, encoding="utf-8")
