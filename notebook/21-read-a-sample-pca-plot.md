# Read a sample PCA plot

Principal component analysis (PCA) compresses thousands of measurements into a few directions of variation. In a bulk sample plot, each point represents one library.

## Figure 21 · Seven libraries projected onto two axes

**Treatment**

![PC1 explains 36.9% and PC2 explains 30.7% of variance. The same seven sample points are labeled by condition. Labels 176 to 182 denote GSM461176 to GSM461182.](figures/21-1.png)

**Sequencing layout**

![PC1 explains 36.9% and PC2 explains 30.7% of variance. The same seven sample points are labeled by layout. Labels 176 to 182 denote GSM461176 to GSM461182.](figures/21-2.png)

**Caption** · PC1 captures 36.9% of the variance and PC2 captures 30.7%. Each point is one GSM accession, abbreviated to its last three digits.

## Read the axes and labels

PC1 is the direction that captures the most variation in the transformed table. PC2 captures the next most variation along a perpendicular direction. The percentages show how much each axis captures. Points close together have similar projections onto these two directions.

This plot uses the project’s seven real libraries. We retained features with at least 10 counts in three libraries, calculated log2(CPM + 1), then centered each feature across libraries. The plotted transformation is a teaching choice. DESeq2 tutorials commonly use a variance-stabilizing transformation for this task.

## Recolor the same coordinates

Switch between treatment and sequencing layout. Color answers which metadata label each point carries. It does not enter this PCA calculation. If a point looks unusual, inspect its sample sheet and quality report before deciding how to handle it.

## Check your understanding

Can you assign a biological cause simply because two groups separate on PC1?

### Answer

The plot shows variation associated with the labels. Compare technical factors and biological replicates, then evaluate the planned contrast in a model that reflects the study design.

## Course reading

- [Love, Huber and Anders · DESeq2 vignette](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html)
- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
