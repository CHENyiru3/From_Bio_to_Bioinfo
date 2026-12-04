# Compare donors with pseudobulk

Cells from one donor share biology and handling. Treating every cell as an independent donor can make a condition difference appear more precise than it is.

## Figure 32 · Sum the same gene within each donor and cell type

| Sample | B-cell gene counts | Pseudobulk count |
| --- | --- | --- |
| Donor 1 · control | 2 + 0 + 1 | 3 |
| Donor 2 · control | 4 + 1 | 5 |
| Donor 3 · treated | 1 + 0 + 1 | 2 |
| Donor 4 · treated | 0 + 1 | 1 |

**Caption** · Worked example with independent donors. In an actual matrix, sum each gene separately and retain sample metadata.

## Sum within the biological sample

For a cell type of interest, start with raw gene counts. Group cells by biological sample and cell type. For a paired design, also keep each condition within each donor separate. Sum each gene within each group. Each resulting **pseudobulk** column represents one biological sample within that cell type.

In a paired experiment, a donor measured in two conditions contributes two columns. Account for donor pairing in the model. Record the number of contributing cells. A missing cell type in one sample is different from observing a well-sampled cell type with zero counts for one gene.

## Separate abundance from expression

“How many B cells did we recover?” concerns cell-type abundance. “Does this gene change among B cells?” concerns expression within a cell type. The denominators and models differ.

## Check your understanding

A researcher has 2,700 cells from a single donor. How many independent donors can contribute to a between-donor treatment test?

### Answer

One. These cells can characterize that specimen. A population-level condition comparison needs independent biological samples in suitable groups.

## Course reading

- [Bioconductor coursebook · DE analyses between conditions](https://bioconductor.org/books/3.18/OSCA.multisample/multi-sample-comparisons.html)
- [Love, Huber and Anders · DESeq2 vignette](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html)
