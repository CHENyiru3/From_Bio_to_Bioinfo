# From_Bio_to_Bioinfo

**Bioinformatics at the Bench** is a 50-lesson desktop textbook for biologists who are new to programming. It starts with Linux and Conda, teaches R and Python side by side, then applies them to bulk RNA-seq, single-cell RNA-seq, paired multiomics and molecular biology tools. The AI-assisted coding lessons cover writing a small request, reading the proposed code and testing its output against known observations.

[Read the textbook](https://chenyiru3.github.io/From_Bio_to_Bioinfo/) · [Browse the editable lessons](notebook/00-Contents.md)

## Using the textbook

Open a lesson from the contents. Inspect the figure, predict the answer to the question, then reveal it. The plots, terminal and sliders work in the browser. **Print book** produces the 50-lesson A4 edition. Each lesson links to the tutorial, documentation or dataset behind its examples. The sources include the Carpentries, Galaxy Training Network, Seurat, Scanpy and Signac.

## Editing a lesson

Open a numbered Markdown file in `notebook/`. Its title, introduction, figure, caption, lesson text, self-check, answer and reading links appear in order. You can edit the tables and code blocks directly. Keep its filename and section markers so navigation and the build can locate the lesson. Place new figures in `notebook/figures/` and use relative Markdown image links. Keep the labels and images in order when editing an overlay pair.

Six visual components have a PNG preview for Markdown readers and an HTML component in `reader/widgets/`. The reader uses the component when it sees that preview's filename. Edit the component to change its behavior, or link a different figure to show a static replacement. The figure title and caption come from the lesson note in either case.

## Previewing edits

Use Python 3.12 in a virtual environment. From the repository root, run:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
```

Open `docs/index.html` in your browser. This file contains the figures, styles and controls and can be read offline.

## Importing edits from a notebook vault

Run the import from the repository root. Give it the folder containing the numbered lessons. It reads the 50 course notes in the book's contents and the figure files they reference. It refreshes the repository's contents page.

```sh
python import_notebook.py "/path/to/Academic/05_Engineering/Bioinfo_notebook"
python build.py
git diff --stat
```

Review the lesson changes and the rendered book. Commit the updated notebook and push to `main` to publish. GitHub Actions rebuilds the HTML and deploys it to this repository's GitHub Pages site. To preview directly from the vault before importing, run `python build.py --notebook "/path/to/Academic/05_Engineering/Bioinfo_notebook"`.
