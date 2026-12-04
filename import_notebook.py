"""Import the course notes and their referenced figures from an edited notebook."""
import argparse
import json
import shutil
from pathlib import Path

import markdown
from lxml import html

from build import READER, ROOT, render


def import_notes(source):
    source = source.resolve()
    dest = ROOT / "notebook"
    if source == dest.resolve():
        raise ValueError("This folder already contains the repository's lesson sources.")

    # Validate all lessons and links before changing the repository copy.
    render(source)
    files = set()
    toc = ["# Bioinformatics at the Bench",
           "A desktop textbook for biologists starting bioinformatics. Begin with the shell and Conda. Each lesson pairs a worked figure with a question and the source tutorial."]
    for unit in json.loads((READER / "units.json").read_text()):
        toc.append(f'## {unit["numeral"]} · {unit["title"]}')
        links = []
        for name in unit["lessons"]:
            files.add(Path(name))
            note = html.fragment_fromstring(markdown.markdown((source / name).read_text(),
                                            extensions=["fenced_code", "tables"]), create_parent="div")
            links.append(f'{int(name[:2])}. [{note.find("h1").text_content()}]({name})')
            for image in note.xpath(".//img[@src]"):
                asset = Path(image.get("src"))
                path = (source / asset).resolve()
                if asset.is_absolute() or ".." in asset.parts or not path.is_relative_to((source / "figures").resolve()):
                    raise ValueError(f"Unsupported figure path in {name}: {asset}")
                if not path.is_file():
                    raise FileNotFoundError(path)
                files.add(asset)
        toc.append("\n".join(links))

    changed = 0
    for relative in sorted(files):
        target = dest / relative
        if not target.exists() or (source / relative).read_bytes() != target.read_bytes():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / relative, target)
            changed += 1
    (dest / "00-Contents.md").write_text("\n\n".join(toc) + "\n")
    print(f"Imported {changed} changed lesson or figure files. Refreshed the contents.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebook", type=Path)
    import_notes(parser.parse_args().notebook)
