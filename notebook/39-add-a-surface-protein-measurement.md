# Add a surface-protein measurement

CITE-seq records RNA alongside signals from tagged antibodies. It gives a second view of cell identity, limited to proteins included in the antibody panel.

## Figure 39 · A paired observation can be discordant

| Cell | CD19 RNA · UMI | CD19 protein · ADT counts |
| --- | --- | --- |
| A | 0 | 28 |
| B | 3 | 31 |
| C | 0 | 1 |

**Caption** · These teaching counts show two different measurement types. A cell can have a protein signal even when the assay captured no RNA for that gene.

## Read two feature types

Antibody-derived tags (ADTs) identify antibodies bound to their targets. A count for the CD19 ADT and a count for CD19 RNA refer to different molecules. Each assay has its own background, sampling and normalization. Keep the assay label with every plot and threshold.

In the Seurat multimodal tutorial, find the two CD19 feature plots in the cord-blood example. They show corresponding cells at the same map positions. RNA and surface protein can differ because of detection limits, background antibody signal or biological timing.

## Inspect disagreements

A cell with little detected CD19 RNA and strong CD19 protein can still support a B-cell interpretation. Examine other markers, the rest of the antibody panel and relevant controls. An antibody absent from the panel yields no measurement for its target.

## Check your understanding

Would subtracting a normalized RNA value from a normalized ADT value quantify a protein surplus?

### Answer

The two values have different measurement scales. Compare patterns within each assay or use a model with a defined cross-assay interpretation.

## Course reading

- [Satija Lab · Using Seurat with multimodal data](https://satijalab.org/seurat/articles/multimodal_vignette)
- [Satija Lab · Weighted nearest neighbor analysis](https://satijalab.org/seurat/articles/weighted_nearest_neighbor_analysis)
