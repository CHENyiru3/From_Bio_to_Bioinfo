# Complete a bulk RNA-seq mini-project

Deliver a small result another biologist can check. The question is whether observed Pasilla RNA abundance differs between the treated and untreated libraries in this study.

## Figure 49 · Three checks for a finished report

| Value | Measurement |
| --- | --- |
| 7 | unique sample IDs |
| 4 / 3 | untreated / treated |
| 906.62 | GSM461176 CPM |

**Caption** · GSM461176 and its condition must remain linked after sorting the input. Compare both language outputs to the original sample table.

## Do the analysis

1. Open your seven-row table from [lesson 4](04-inspect-a-table-as-plain-text.md) using the code in [lesson 11](11-load-the-same-table-in-both-languages.md).
2. Calculate the Pasilla CPM for each sample as on [lesson 13](13-turn-one-count-into-a-rate.md). Plot the points as on [lesson 14](14-plot-every-sample.md).
3. In R, run `tapply(d$cpm, d$condition, median)`. In Python, use `statistics.median` on each group of CPM values. Compare the two medians before rounding.
4. Write a sentence naming the groups, their medians and the unit. Record the layout factor and the contrast you would use for inference.

Keep the seven sample IDs with their values and your code. Check the first sample against the figure before interpreting the groups.

## Check your understanding

What should your note say, and what would justify a stronger inference?

### Answer

In these libraries, median Pasilla abundance was 168.48 CPM in treated samples and 643.72 CPM in untreated samples. Estimate an adjusted treatment effect from all raw feature counts with a layout-aware model. Report its uncertainty, contrast and number of biological samples.

## Course reading

- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
- [Love, Huber and Anders · DESeq2 vignette](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html)
