# Plot every sample

With seven samples, you can show every observation. A dot plot makes differences within each group visible.

## Figure 14 · Seven libraries, seven observations

![Seven real libraries. Untreated Pasilla values range from 553.84 to 906.62 CPM. Treated values range from 156.82 to 286.28 CPM. The labels are the last three digits of each sample accession.](figures/14-1.png)

**Caption** · Circles denote untreated libraries and triangles denote treated libraries. Labels show the final three digits of each GSM accession.

## Draw the points

Continue from [lesson 11](11-load-the-same-table-in-both-languages.md). In R, use the `d` table. In Python, use the `rows` list. Each script puts one point per library on the plot. Libraries in the same group can overlap.

```r
d$cpm <- 1e6 * d$ps_count / d$assigned_total
stripchart(cpm ~ condition, data = d, vertical = TRUE,
           method = "jitter", pch = 19, ylab = "Assigned-count CPM")
```

```python
import matplotlib.pyplot as plt
cpm = [1e6 * int(r["ps_count"]) / int(r["assigned_total"]) for r in rows]
plt.scatter([r["condition"] for r in rows], cpm)
plt.ylabel("Assigned-count CPM")
plt.show()
```

Find the highest untreated point. Use the sample ID to trace it back to the table.

## Check your understanding

Which untreated sample has the highest value? Is the gap between groups enough to assign a p-value?

### Answer

GSM461176 has about 907 CPM. You can describe the seven points directly. Estimating uncertainty requires a model that accounts for variation among independent samples.

## Course reading

- [Data Carpentry · R for Ecologists](https://datacarpentry.github.io/R-ecology-lesson/)
- [Data Carpentry · Python for Ecologists](https://datacarpentry.github.io/python-ecology-lesson/)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
