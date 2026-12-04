# Reduce RNA and ATAC separately

RNA counts and peak counts have different statistical patterns. The Signac workflow prepares a representation for each assay before joining them.

## Figure 36 · Two routes into a common neighborhood analysis

| Assay | Start with | Prepare and reduce | Coordinates |
| --- | --- | --- | --- |
| RNA | Gene counts | SCTransform → PCA | RNA PCs |
| ATAC | Peak counts | TF-IDF → decomposition | ATAC LSI components |

**Caption** · These are the two branches in Signac’s 10x multiome tutorial. The joint graph uses the resulting lower-dimensional representations.

## Read the two routes

For RNA, the tutorial uses SCTransform and PCA. SCTransform models sequencing-depth effects on gene counts. PCA summarizes directions of variation in the resulting expression representation.

For ATAC, term frequency adjusts a peak’s contribution for the amount of signal in a cell. Inverse document frequency gives relatively less emphasis to peaks detected almost everywhere. Together these steps are called TF-IDF. A matrix decomposition then summarizes the weighted peak matrix in a smaller set of coordinates. This approach is called latent semantic indexing (LSI).

## Inspect each representation

Plot each representation against sequencing depth and known cell labels. A component that mainly reflects depth may distort a neighborhood. The decision to omit a component needs evidence from that dataset. Save the components used for each assay.

## Check your understanding

Two equally strong peaks occur in different numbers of nuclei. Which one generally gets more inverse-frequency weight?

### Answer

The peak seen in fewer nuclei. That weighting can help distinguish a subgroup. A rare peak can also reflect noise, so frequency alone does not establish biological relevance.

## Course reading

- [Stuart Lab · Joint RNA and ATAC analysis](https://stuartlab.org/signac/articles/pbmc_multiomic)
- [Satija Lab · Weighted nearest neighbor analysis](https://satijalab.org/seurat/articles/weighted_nearest_neighbor_analysis)
