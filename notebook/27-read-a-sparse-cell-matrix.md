# Read a sparse cell matrix

Many genes have zero detected molecules in a given cell. A sparse matrix stores the locations and values of nonzero entries efficiently.

## Figure 27 · A small window into the PBMC3k matrix

| gene | cell_1 | cell_2 | cell_3 | cell_4 | cell_5 | cell_6 |
| --- | --- | --- | --- | --- | --- | --- |
| CD3D | 4 | 0 | 10 | 0 | 0 | 1 |
| TCL1A | 0 | 0 | 0 | 0 | 0 | 0 |
| MS4A1 | 0 | 6 | 0 | 0 | 0 | 0 |

**Caption** · Numbers are the original observed counts. Darker swatches indicate larger counts. Cell 1 through cell 6 retain the tutorial’s column order.

## Inspect six real cells

The figure uses the first six cell columns shown in the Seurat PBMC3k tutorial. We shortened their labels and kept their order. The printed dots in the original matrix represent zeros. A zero means the assay detected no molecule for this gene and cell. Sampling can miss an expressed transcript.

Read the CD3D row from left to right. In R, try `sum(c(4, 0, 10, 0, 0, 1))`. In Python, try `sum([4, 0, 10, 0, 0, 1])`. Both return 15.

R readers often encounter genes in rows and cells in columns. Scanpy’s AnnData object ordinarily uses cells in rows and genes in columns. Check the axis labels before summing.

## Check your understanding

How many CD3D molecules were detected in cell 3? What is the CD3D total across the six displayed cells?

### Answer

Cell 3 has 10. The six-cell sum is 4 + 0 + 10 + 0 + 0 + 1 = 15. This total covers one named gene in six cells.

## Course reading

- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
- [10x Genomics · Feature barcode matrices](https://www.10xgenomics.com/support/software/cell-ranger/latest/analysis/outputs/cr-outputs-mex-matrices)
- [Scanpy · PBMC3k worked tutorial](https://scanpy.readthedocs.io/en/stable/tutorials/basics/clustering-2017.html)
