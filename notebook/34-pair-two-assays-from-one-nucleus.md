# Pair two assays from one nucleus

A multiome experiment can collect RNA and accessible chromatin from the same nucleus. The two measurements have different features but share a nucleus identity.

## Figure 34 · Match measurements by nucleus ID

| Nucleus · barcode suffix | RNA UMI total | ATAC peak-count total |
| --- | --- | --- |
| AAGGAATC-1 | 8,380 | 55,582 |
| AATCCCTT-1 | 3,771 | 20,495 |
| AATGCGCT-1 | 6,876 | 16,674 |

**Caption** · First three nuclei from the 10x matrix used in Signac. The figure shows barcode suffixes for readability. Use full barcodes and sample IDs in an analysis. Totals sum feature counts within each assay.

## Match identities before values

The RNA matrix has genes as features. The chromatin matrix has genomic regions as features. Match columns by the combination of sample and barcode. A barcode string can recur in another library. Reordering columns by eye can silently pair unrelated profiles.

If the assays come from different cells, a computational match estimates correspondence. It cannot turn those cells into directly measured pairs. Record which type of evidence you have.

## Read the Signac example

The Signac tutorial uses gene expression and chromatin accessibility from human blood cells profiled with a 10x multiome assay. It stores both assays in one object. The downstream workflow can select the same nuclei from each matrix using their shared identifiers.

Imagine sorting the ATAC rows from smallest to largest count. Use the barcode suffixes in the figure to recover each RNA–ATAC pair. With the RNA rows still in their original order, which nucleus would receive the wrong ATAC total first?

## Check your understanding

Find the barcode ending in `AAGGAATC-1`. Which ATAC total belongs with its 8,380 RNA UMIs?

### Answer

The same nucleus has 55,582 summed peak counts. A join on unique sample and barcode IDs keeps that pair together after either table is sorted.

## Course reading

- [Stuart Lab · Joint RNA and ATAC analysis](https://stuartlab.org/signac/articles/pbmc_multiomic)
- [10x Genomics · Paired PBMC dataset, ARC v1.0.0](https://www.10xgenomics.com/datasets/pbmc-from-a-healthy-donor-granulocytes-removed-through-cell-sorting-10-k-1-standard-1-0-0)
