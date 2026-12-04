# Read a peak–gene association

If accessibility at a peak and expression of a nearby gene rise together, the pattern suggests a regulatory hypothesis. Several explanations can produce the same association.

## Figure 38 · Align the accessibility tracks on one genomic axis

![Schematic coverage in the same interval for B and T groups. The B-group track has a larger central peak. Both tracks align to the same gene model below; heights share a common scale.](figures/38-1.png)

**Caption** · Illustrative tracks on a common scale. The published Signac figure adds the actual MS4A1 locus, linked peaks, and RNA expression.

## Read the coverage plot

In Signac’s `CoveragePlot` at MS4A1, each group has a track of aggregate accessibility along the same genomic axis. The gene annotation locates the gene. The accompanying RNA panel shows expression. Curves drawn between peaks and genes summarize calculated links. A curve is not a physical contact measurement.

The tutorial’s `LinkPeaks` step evaluates correlations between nearby peak accessibility and gene expression against a background. Cell-type composition, depth and shared cell state can influence the pattern. Aggregating sparse data makes tracks easier to see but hides variation among cells.

## Limit the inference

A defensible statement names the region, gene, group, assembly and association. Stronger evidence for a regulatory effect would come from an independent measurement designed to distinguish competing explanations.

## Check your understanding

B cells show both an accessible peak and MS4A1 RNA. What can you conclude from that display alone?

### Answer

The two signals are compatible with a group-associated relationship. The display alone cannot show that changing the peak would change MS4A1 expression.

## Course reading

- [Stuart Lab · Joint RNA and ATAC analysis](https://stuartlab.org/signac/articles/pbmc_multiomic)
