# Set up a project folder

The same program can find its inputs on two computers if both projects use the same folder structure. This book uses one project named `bio-course`.

## Figure 03 · One root for the analysis

```text
bio-course/
  data/       input tables
  scripts/    commands you write
  results/    generated tables and figures
```

**Caption** · Use the project root as your starting folder. Relative paths then work on another computer with the same folder structure.

## Create the project folders

Open a terminal. Run these commands one line at a time. The first line creates the three folders. The second makes the project root your current folder.

```bash
mkdir -p ~/bio-course/data ~/bio-course/scripts ~/bio-course/results
cd ~/bio-course
pwd
ls
```

You should see `data`, `scripts` and `results`. Keep source tables in `data`. Save your own commands in `scripts`. Write calculated tables and figures to `results`.

## Check your understanding

From the project root, which command lists the contents of the input folder?

### Answer

Run `ls data`. To enter that folder, run `cd data`. Check your location with `pwd`.

## Course reading

- [Software Carpentry · Working With Files and Directories](https://swcarpentry.github.io/shell-novice/03-create.html)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
