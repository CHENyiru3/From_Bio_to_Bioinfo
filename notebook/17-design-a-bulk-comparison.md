# Design a bulk comparison

Bulk RNA sequencing measures RNA collected from many cells together. The biological question in the Galaxy course is how RNA abundance changes after Pasilla depletion in fruit-fly cells.

## Figure 17 · Both layouts occur in both conditions

| Biological condition | Single-end | Paired-end | Total libraries |
| --- | --- | --- | --- |
| Untreated | 2 | 2 | 4 |
| Treated | 1 | 2 | 3 |
| Total | 3 | 4 | 7 |

**Caption** · Counts of biological libraries in the Galaxy Pasilla exercise. Paired-end denotes the read layout.

## Identify the independent unit

Each column in the full matrix represents one library. The course compares three treated biological samples with four untreated samples. Sequencing both ends of a fragment produces two reads from the same fragment. Those reads still belong to one sample.

The **contrast** states the direction of comparison. We will use treated relative to untreated. The **design** also records a technical difference. Some libraries were sequenced from one end and others from both ends.

## Check what the design can separate

Both conditions contain both layouts. The analysis can therefore estimate a treatment difference while accounting for layout. If every treated library had one layout and every untreated library had the other, these two effects would be inseparable in this experiment.

## Check your understanding

Would sequencing the same treated library twice give the study a fourth independent treated sample?

### Answer

No. The two runs share the same biological material. Combine or account for those technical observations while preserving the original sample identity.

## Course reading

- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
- [Love, Huber and Anders · DESeq2 vignette](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
