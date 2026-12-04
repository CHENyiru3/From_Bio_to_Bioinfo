# Run the Galaxy bulk tutorial

Galaxy runs bioinformatics programs through a browser. Its history records datasets, tool settings and outputs. Start this exercise at the tutorial’s “Import all count files” step.

## Figure 23 · Map study labels into Galaxy

1. **Seven count files** — one file per library
2. **Two factors** — treatment and layout
3. **One contrast** — treated / untreated
4. **Results** — effects and uncertainty

**Caption** · Start at the course’s prepared count files. The raw FASTQ downloads are much larger and are unnecessary for this exercise.

## Follow the published analysis

1. Open a Galaxy server from the tutorial. Create an empty history.
2. Copy the seven featureCounts URLs from the tutorial into Galaxy’s URL upload box.
3. Preview a file. Its first column contains feature IDs and its second contains counts.
4. Open DESeq2. Assign three files to treated and four to untreated for the treatment factor.
5. Follow the tutorial’s second factor for paired-end versus single-end sequencing. Use its specified input and output settings.
6. Run the tool. Inspect the results table and the diagnostic plots in the history.

The same file participates in one level of each factor. Use the accession to verify each assignment against the sample sheet. Preserve the course’s contrast order when you interpret positive and negative values. Galaxy server queues can delay a job.

## Check your understanding

What can you check while the job runs, and what should you save once it finishes?

### Answer

Check the seven accession-to-factor assignments. Save the history or workflow, tool version, contrast and complete result table. You can compare the sign for Pasilla with the descriptive exercise on [page 24](24-follow-pasilla-through-the-analysis.md).

## Course reading

- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
- [Galaxy Training Network · A short introduction to Galaxy](https://training.galaxyproject.org/training-material/topics/introduction/tutorials/galaxy-intro-short/tutorial.html)
