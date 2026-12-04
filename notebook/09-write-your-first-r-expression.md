# Write your first R expression

A script is a text file containing commands in order. In R, a vector holds several values. Start with three counts of CD3D RNA from the public blood-cell tutorial.

## Figure 09 · A vector of three observed counts

```r
counts <- c(4, 0, 10)
print(counts[1])
print(sum(counts))
```

```text
[1] 4
[1] 14
```

**Caption** · The first three CD3D counts shown in Seurat’s PBMC3k example are 4, 0 and 10.

## Read the three lines

The arrow `<-` assigns a value to a name. The function `c()` combines numbers into a vector. Square brackets select a position. In R, the first position is 1. The function `sum()` adds the values.

## Save and run your first R script

In the project root, enter `nano scripts/hello.R`. Paste the three R lines from the figure. Press Ctrl+O, Enter and Ctrl+X to save and exit. Run the script in the shell.

```bash
conda activate bio-start
Rscript scripts/hello.R
```

R prints 4 and 14. A display prefix such as `[1]` identifies the position of the first printed value. To try one expression at a time, type `R` in the shell. Return to the shell with `q("no")`.

## Check your understanding

Change the third value from 10 to 11 in your script. Predict both outputs before you run it.

### Answer

The first value is still 4. The sum becomes 15. You changed one element of a vector and checked which output depended on it.

## Course reading

- [Data Carpentry · R for Ecologists](https://datacarpentry.github.io/R-ecology-lesson/)
- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
