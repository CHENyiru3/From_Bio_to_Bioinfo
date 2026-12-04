# Create an analysis environment

An environment is a named collection of programs. Activating one changes which program runs when you type a name such as `python`.

## Figure 07 · The recipe and the active tools

```yaml
name: bio-start
channels:
  - conda-forge
  - nodefaults
dependencies:
  - python=3.12
  - r-base
  - matplotlib-base
```

**Caption** · The YAML file is the recipe. Activating bio-start selects the executables installed from that recipe.

## Save the recipe and create the environment

In your project root, open a plain-text editor with `nano environment.yml`. Paste the YAML from the figure and preserve its indentation. Press Ctrl+O, Enter and Ctrl+X to save and exit.

```bash
cd ~/bio-course
conda env create -f environment.yml
conda activate bio-start
python --version
Rscript --version
```

The first Conda command reads your saved recipe. It needs an internet connection to fetch packages. The list requests Python 3.12, base R and Matplotlib for plotting. The solver selects compatible builds for your operating system.

After a new login, change back to the project folder and activate `bio-start` again. Use `conda info --envs` to find the active environment. An asterisk marks it. To leave it, run `conda deactivate`.

## Check your understanding

You already see `bio-start` in the environment list. How can you use it this afternoon?

### Answer

Run `conda activate bio-start`. Check both versions. Creating the same environment again is unnecessary.

## Course reading

- [Conda · Managing environments](https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html)
- [conda-forge · Miniforge installation guide](https://github.com/conda-forge/miniforge)
