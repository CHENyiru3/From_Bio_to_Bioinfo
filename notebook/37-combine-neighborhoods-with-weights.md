# Combine neighborhoods with weights

RNA can separate two cells that look similar in ATAC, and the reverse can happen. Weighted nearest neighbors (WNN) lets the relative information from each assay vary by cell.

## Figure 37 · Which neighbor is closer?

![Which neighbor is closer?](figures/37-preview.png)

**Caption** · Teaching score = RNA weight × RNA similarity + remaining weight × ATAC similarity. The published WNN method learns cell-specific weights.

## Move the weight

The teaching control gives a reference cell two candidate neighbors. A matches RNA better. B matches ATAC better. Move the RNA weight and watch which combined similarity is larger. At equal weights, the example gives a tie.

## Connect this picture to WNN

In the real workflow, the program learns cell-specific modality weights from within-assay and cross-assay neighborhood predictions. It builds a joint neighbor graph from the assay representations. Our hand-set two-number average illustrates the effect of weighting. It omits the prediction and graph-building steps.

Look at the RNA-only, ATAC-only and joint maps. Inspect whether a newly separated group has marker support and usable quality in the contributing assay. A modality weight describes local information in this dataset. It provides no direct evidence of biological causation.

## Check your understanding

If a cell’s RNA weight is high, does that mean it contains a high absolute amount of RNA?

### Answer

No. The weight describes how informative RNA is for defining that cell’s neighborhood relative to the other assay. RNA amount and sequencing depth are separate quantities.

## Course reading

- [Satija Lab · Weighted nearest neighbor analysis](https://satijalab.org/seurat/articles/weighted_nearest_neighbor_analysis)
- [Stuart Lab · Joint RNA and ATAC analysis](https://stuartlab.org/signac/articles/pbmc_multiomic)
