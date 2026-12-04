# Filter samples and count groups

A filter asks a yes-or-no question of each row. Write the question in words first. Here it is “Does this sample belong to the treated group?”

## Figure 12 · Select the treated sample IDs

```r
keep <- d$condition == "treated"
print(d$sample[keep])
```

```python
ids = []
for row in rows:
    if row["condition"] == "treated":
        ids.append(row["sample"])

print(ids)
```

**Caption** · These blocks use the objects created on page 11. In a saved script, include the import before the filter.

## Keep the records you mean

Continue with the objects from [page 11](11-load-the-same-table-in-both-languages.md). In R, `==` compares each condition with a word. The result is a vector of true or false values. In `d[keep, ]`, the expression before the comma selects rows. The empty position after the comma keeps all columns.

The Python loop visits one record at a time. The indented instruction runs for each record that meets the condition. `append` adds that record’s sample ID to the list.

## Check the result two ways

You should see GSM461179, GSM461180 and GSM461181. Count the conditions by changing `cut -f3` to `cut -f2` in [lesson 5](05-ask-a-question-with-a-pipe.md). This simple cross-check catches a common mistake. Selecting a substring such as “treat” would also include “untreated.”

## Check your understanding

How many rows should the same filter return for `untreated`?

### Answer

Four. Three treated plus four untreated accounts for every row in the project table. Test exact equality in both languages.

## Course reading

- [Data Carpentry · R for Ecologists](https://datacarpentry.github.io/R-ecology-lesson/)
- [Data Carpentry · Python for Ecologists](https://datacarpentry.github.io/python-ecology-lesson/)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
