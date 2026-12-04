# Match a claim to its evidence

A bulk library, a single cell and a paired nucleus answer different questions. Finish by writing a short evidence note for each of the three published examples.

## Figure 50 · Three questions need three kinds of evidence

| Published example | Unit you observe | Claim you can examine |
| --- | --- | --- |
| Galaxy · Pasilla | Independent fly-cell sample | Treatment-associated expression |
| Seurat · PBMC3k | Cell from one blood donor | Within-donor cell identity |
| Signac · RNA + ATAC | Nucleus measured in two assays | Peak–gene association |

**Caption** · Each row belongs to its own study. Keep study identity with every statement you put in the final report.

## Assemble your final handoff

1. For the fly study, cite the source, state the contrast and include your seven-point plot.
2. For PBMC3k, choose a candidate B-cell group. Record two markers and the number of independent donors in this example.
3. For the paired multiome tutorial, identify one gene and a nearby accessibility signal. Record both measurement types.
4. Add one limit to each statement. Attach the analysis note, scripts and environment recipe to your handoff.

These are three separate studies. Their species, samples and assays differ. Comparisons across them in this book concern what each measurement can establish.

## Continue from the matching source

For a complete bulk analysis, return to Galaxy’s count-to-results exercise. For cell annotation, repeat Seurat or Scanpy with additional marker genes. For a chromatin question, trace a second locus in Signac’s paired-assay tutorial.

## Check your understanding

A collaborator says, “The fly treatment changed B cells by opening the human MS4A1 peak.” Which part of the evidence connects these claims?

### Answer

None of the three studies measured that chain of events. Report the fly treatment comparison, the one-donor blood-cell annotation and the human peak–gene association separately. Testing a connecting mechanism would require a study that measures the relevant variables in a suitable biological system.

## Course reading

- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
- [Stuart Lab · Joint RNA and ATAC analysis](https://stuartlab.org/signac/articles/pbmc_multiomic)
