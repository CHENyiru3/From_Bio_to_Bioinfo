# Read an effect and its uncertainty

A differential-expression table estimates how much a feature changed and how uncertain that estimate is. Read the contrast before you read the sign.

## Figure 22 · Three different gene-level results

| Gene | log2 fold change | Standard error | Adjusted p |
| --- | --- | --- | --- |
| A | +1.2 | 0.20 | 0.003 |
| B | −2.0 | 1.30 | 0.38 |
| C | +0.3 | 0.06 | 0.010 |

**Caption** · Illustrative coefficients and adjusted results. Magnitude, direction and uncertainty answer different questions.

## Decode one row

For treated relative to untreated, a log2 fold change of +1 means twice the estimated abundance. A value of −1 means half as much. A value of zero means a ratio of one. The standard error describes uncertainty in the estimated coefficient. A large effect with a large standard error can still be imprecise.

A p-value describes how unusual the test statistic would be under the null model. Testing many genes creates many opportunities for small p-values by chance. DESeq2 usually reports Benjamini–Hochberg adjusted p-values in `padj`. Under its assumptions, a chosen false discovery rate limits the expected proportion of false discoveries among reported discoveries over repeated studies.

## Read missing values carefully

A missing adjusted p-value can arise when a low-count feature is filtered before adjustment. Inspect its counts and test fields. Do not enter zero in its place.

## Check your understanding

In the example, which gene meets both `padj < 0.05` and an absolute log2 fold change of at least 1?

### Answer

Gene A meets both conditions. Gene B has a large point estimate and weak evidence. Gene C has a small adjusted p-value and a smaller effect.

## Course reading

- [Love, Huber and Anders · DESeq2 vignette](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html)
- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
