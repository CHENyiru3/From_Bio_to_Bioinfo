# Read an accessibility profile

ATAC-seq identifies DNA regions accessible to a transposase. A **peak** is a genomic interval with enriched signal. Accessibility at a region can vary between cell types.

## Figure 35 · Inspect the shape around a transcription start site

![Two schematic insertion profiles over the same genomic window. A has a strong enrichment centered at the transcription start site. B is much flatter.](figures/35-1.png)

**Caption** · Schematic insertion density on a common scale. Profile A has stronger TSS enrichment than B. The horizontal axis is distance in kilobases.

## Read the units

A fragment has two ends. A fragments file records genomic positions and a barcode. A peak-by-cell matrix counts signal in each chosen interval for each cell. The reference build and peak definition determine which positions are comparable.

**TSS enrichment** measures how strongly insertions concentrate around transcription start sites compared with flanking regions. **FRiP** is the fraction of fragments in called peaks, using the pipeline’s specified denominator. The distribution of fragment lengths also carries information about nucleosome organization.

## Compare several metrics

In Signac’s tutorial, inspect the relationship between ATAC count and TSS enrichment. Look at RNA quality for the same nuclei. The example profiles above are schematic. A low ATAC signal and a strong RNA profile can coexist. Record losses per sample and per assay when applying a joint filter.

## Check your understanding

Two analyses use different peak sets. Can you interpret their FRiP values as if the numerator were defined identically?

### Answer

The peak sets change which fragments count as “in peaks.” Compare definitions, reference, peak sets and denominators before comparing values.

## Course reading

- [Stuart Lab · Joint RNA and ATAC analysis](https://stuartlab.org/signac/articles/pbmc_multiomic)
- [10x Genomics · Cell Ranger ARC web summary](https://www.10xgenomics.com/support/software/cell-ranger-arc/latest/analysis/outputs/web-summary)
