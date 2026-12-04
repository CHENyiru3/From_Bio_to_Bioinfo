# Compare libraries of different depths

CPM makes simple proportions visible. A formal comparison also needs to account for how the RNA mixture changes between samples.

## Figure 20 · What happens when depth changes?

![What happens when depth changes?](figures/20-preview.png)

**Caption** · Teaching values. At 2× depth, 20/2,000 gives 10,000 CPM. If the count stays at 10, the same denominator gives 5,000 CPM.

## Try a depth change

In the figure, increase the assigned counts while keeping the gene’s share constant. The raw counts change, but the CPM stays level. Now keep that gene’s count fixed and increase the total. The gene’s share falls.

## How DESeq2 handles this question

DESeq2 normally estimates a **size factor** for each sample from counts across many features. Its default method compares each gene with a typical value for that gene across samples, then uses a median of usable ratios. This limits the influence of a few very abundant genes. The approach relies on there being enough genes with relatively stable behavior or balanced changes.

Supply the complete raw count matrix for the standard count workflow. The course’s one-gene CPM summary is useful for plotting and hand checks. It discards the information the model needs to estimate these factors and variability.

## Check your understanding

Can an ordinary relative-abundance comparison establish that every RNA molecule doubled per cell?

### Answer

A uniform increase can leave relative proportions unchanged. Measuring an absolute change needs an appropriate external reference or an independent measurement tied to cell number.

## Course reading

- [Love, Huber and Anders · DESeq2 vignette](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html)
- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
