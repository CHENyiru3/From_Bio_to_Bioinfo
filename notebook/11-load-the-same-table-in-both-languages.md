# Load the same table in both languages

A table import should preserve sample IDs, column names and the unit of each row. Check these before you calculate anything.

## Figure 11 · One input, two readers

```r
d <- read.delim("data/samples.tsv")
print(nrow(d))
print(d$sample[1])
```

```python
import csv
with open("data/samples.tsv") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))

print(len(rows), rows[0]["sample"])
```

**Caption** · Both readers load seven sample records. Run each block in its own language, from the project root.

## Try each reader

Start R or Python in the project folder. Use the matching example above. In R, `read.delim` expects tabs and a header. A data frame stores columns that can have different types. The dollar sign selects a named column.

In Python, `DictReader` makes a record for each row. The header supplies the keys. `with` closes the file when its indented block ends. In the interactive Python shell, enter a blank line after the indented block. Numeric fields arrive as text. Use `int()` before doing arithmetic.

## Verify the import

Both examples should show seven rows and the first sample ID, `GSM461176`. If the reader sees one long column, check the delimiter. A tab is written as `\t` inside a Python string.

## Check your understanding

In Python, what changes when you evaluate `int(rows[0]["ps_count"])`?

### Answer

The string of digits becomes the integer 22437. This conversion lets Python add two counts numerically. Adding two strings would join their text.

## Course reading

- [Data Carpentry · R for Ecologists](https://datacarpentry.github.io/R-ecology-lesson/)
- [Data Carpentry · Python for Ecologists](https://datacarpentry.github.io/python-ecology-lesson/)
