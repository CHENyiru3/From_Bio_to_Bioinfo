# Write your first Python expression

Python can ask the same question about the same three cells. Its list notation and its first position differ from R.

## Figure 10 · The same three observations in Python

```python
counts = [4, 0, 10]
print(counts[0])
print(sum(counts))
```

```text
4
14
```

**Caption** · A list keeps the order of its items. The first item has index 0.

## Run the three lines

The equals sign assigns a value to a name. Brackets around comma-separated values create a list. A second pair of brackets can select an item. Position 0 is the first item. The function `print()` shows a value.

## Save and run your first Python script

In the project root, enter `nano scripts/hello.py`. Paste the three Python lines from the figure. Press Ctrl+O, Enter and Ctrl+X to save and exit. Run the script in the shell.

```bash
conda activate bio-start
python scripts/hello.py
```

Python prints 4 and 14. For an interactive session, type `python` in the shell. Enter `counts = [4, 0, 10]`, then `counts[2]`. Return to the shell with `exit()`.

## Check your understanding

What does Python print for `counts[1]`? Which R expression selects that same observation?

### Answer

Python prints 0, the second list item. R selects the second vector element with `counts[2]`. Index 0 in R selects an empty result.

## Course reading

- [Data Carpentry · Python for Ecologists](https://datacarpentry.github.io/python-ecology-lesson/)
- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
