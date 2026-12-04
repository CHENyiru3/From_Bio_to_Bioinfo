# Follow Pasilla through the analysis

Look up one gene from the study question. The fruit-fly symbol is `ps` and the FlyBase ID is `FBgn0261552`. Use the stable ID when searching a count or result table.

## Figure 24 · The observed Pasilla group medians

| Value | Measurement |
| --- | --- |
| 643.72 | untreated CPM · 4 libraries |
| 168.48 | treated CPM · 3 libraries |

**Caption** · Medians use sample-level CPM before rounding. The modeled contrast uses the whole count matrix and accounts for layout.

## Compare the descriptive and model outputs

Inspect the seven Pasilla CPM values. The treated median is 168.48 CPM and the untreated median is 643.72 CPM. These numbers summarize independent samples. They do not account for sequencing layout.

In the Galaxy DESeq2 result, find `FBgn0261552`. Read the contrast, modeled log2 fold change and adjusted p-value. Under the course’s treated-relative-to-untreated contrast, the Pasilla estimate is negative.

## Trace the model in the source tutorials

Use the Galaxy setup in [lesson 23](23-run-the-galaxy-bulk-tutorial.md). DESeq2 takes raw integer counts for all genes and sample metadata for layout and condition. The R vignette shows how to specify `~ layout + condition` for a count matrix with genes in rows. The PyDESeq2 tutorial uses a sample-by-gene table. In either language, match sample IDs before fitting.

For Pasilla, record the numerator, denominator, estimated log2 fold change, standard error and adjusted p-value. Check the sign against your descriptive plot.

## Check your understanding

Which value supports a statement about between-group uncertainty?

### Answer

The standard error describes uncertainty in the estimated log2 fold change. The group medians describe the seven libraries. In the results, use the adjusted p-value to assess evidence after testing many genes.

## Course reading

- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
- [Love, Huber and Anders · DESeq2 vignette](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html)
- [PyDESeq2 · Step-by-step Python workflow](https://pydeseq2.readthedocs.io/en/latest/auto_examples/plot_step_by_step.html)
- [FlyBase · Dmel ps gene record](https://flybase.org/reports/FBgn0261552.html)
