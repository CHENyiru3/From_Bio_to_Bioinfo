# Read an error and repair it

An error message describes something the program encountered. Use the file name, line and error type to narrow the search.

## Figure 15 · A working-directory mismatch

1. **Script runs from** — bio-course/results/
2. **It tries to open** — data/samples.tsv
3. **It searches inside** — results/data/

**Caption** · The path is relative to the process’s current folder. Run the scripts in this project from bio-course.

## Reproduce a file error

Start in `~/bio-course` after creating the table in [lesson 4](04-inspect-a-table-as-plain-text.md). Run these shell commands one at a time.

```bash
cd results
python -c 'print(open("data/samples.tsv").readline())'
```

Python reports `FileNotFoundError`. Run `pwd` and `ls`. Type `cd ..` and repeat the Python command. It now prints the header. The same relative path points to different places when the working folder changes.

A missing file, an unknown column and a text value in a numerical calculation have different fixes. Read the missing name exactly as printed. Make one change, then retry with the same input.

## Check your understanding

Your script opens the file, but Python reports `KeyError: 'Condition'`. Where should you look?

### Answer

Inspect the header or print `list(rows[0])`. This file spells the column `condition` with a lowercase c. Changing directories would leave this spelling mismatch in place.

## Course reading

- [Data Carpentry · Python for Ecologists](https://datacarpentry.github.io/python-ecology-lesson/)
- [Data Carpentry · R for Ecologists](https://datacarpentry.github.io/R-ecology-lesson/)
