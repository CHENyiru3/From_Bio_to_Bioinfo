# Turn one count into a rate

Two libraries can have different numbers of assigned counts. For a first comparison, express a gene’s count per million assigned counts in its own library.

## Figure 13 · Calculate Pasilla CPM for the first sample

```r
d$cpm <- 1e6 * d$ps_count / d$assigned_total
print(round(d$cpm[1], 2))
```

```python
r = rows[0]
cpm = 1_000_000 * int(r["ps_count"]) / int(r["assigned_total"])
print(round(cpm, 2))
```

**Caption** · Read the table on page 11 first. Both expressions round to 906.62 counts per million assigned.

## Calculate one row by hand

For sample GSM461176, divide 22,437 by 24,748,050. Multiply by one million. The result rounds to 906.62 counts per million (CPM). It describes the gene’s share of this sample’s assigned counts.

In R, arithmetic on two columns works row by row. In Python, the line above converts both text fields before dividing. Keep full precision during the calculation. Round the number for display.

## Name the denominator

`assigned_total` is the sum across all 23,932 feature rows in the source file. The total includes many features beyond Pasilla. A sum from a short list of favorite genes would answer a different question.

## Check your understanding

Suppose the sequencer sampled twice as many fragments, and both numbers doubled. What would happen to CPM?

### Answer

The fraction would stay the same. Absolute counts would double. A change in the mixture of RNAs can still change this fraction, even when the amount of Pasilla RNA per cell is stable.

## Course reading

- [Data Carpentry · R for Ecologists](https://datacarpentry.github.io/R-ecology-lesson/)
- [Data Carpentry · Python for Ecologists](https://datacarpentry.github.io/python-ecology-lesson/)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
