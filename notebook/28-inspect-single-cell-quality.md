# Inspect single-cell quality

Quality control (QC) asks whether a barcode gives a usable profile for your question. Several measurements together are more informative than a universal cutoff.

## Figure 28 · Explore a mitochondrial threshold

![Explore a mitochondrial threshold](figures/28-preview.png)

**Caption** · Each value is the mitochondrial share of counts for one invented profile. Real QC decisions use several metrics and the sample context.

## Read three measurements together

Total UMI count measures detected molecules. The number of detected genes measures how many genes have a nonzero count. The mitochondrial fraction is the share of counts assigned to mitochondrial genes. An unusually high fraction can accompany damaged cells. Tissue biology and sample preparation can also affect it.

A barcode with many counts and many genes can contain two cells, called a **doublet**. **Ambient RNA** is RNA from the surrounding material that enters a droplet. Both can confuse cell-type labels. Examine joint distributions for each sample and record how many cells each decision removes.

## Change the example threshold

Move the threshold in the figure. The control applies only the mitochondrial rule to five teaching profiles. In a real analysis, inspect counts, genes and sample context before excluding any group.

## Check your understanding

Why could the same mitochondrial threshold remove a healthy population in one tissue?

### Answer

Cell types differ in energy use and RNA composition. Compare the distribution within that tissue, by sample and by plausible cell type. Document the sensitivity of your conclusion to the threshold.

## Course reading

- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
- [Scanpy · Preprocessing and clustering](https://scanpy.readthedocs.io/en/stable/tutorials/basics/clustering.html)
