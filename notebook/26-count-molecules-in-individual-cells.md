# Count molecules in individual cells

In bulk RNA-seq, a column usually represents a library. In droplet single-cell RNA-seq, a column can represent one captured cell barcode.

## Figure 26 · Count distinct molecular labels within a cell

| Read | Cell barcode | Gene | UMI |
| --- | --- | --- | --- |
| 1 | A | CD3D | u1 |
| 2 | A | CD3D | u1 |
| 3 | A | CD3D | u2 |
| 4 | B | CD3D | u1 |

**Caption** · Short labels stand in for nucleotide barcodes. Three reads in A represent two distinct UMI labels for CD3D.

## Follow the two labels

A **cell barcode** links reads to a droplet. A **unique molecular identifier**, or UMI, labels a captured RNA-derived molecule. Within one barcode and gene, reads sharing a UMI can represent amplified copies of one original molecule. The counting program handles sequencing errors and possible UMI collisions.

Droplets and cells do not always correspond one to one. An empty droplet can contain background RNA. A droplet containing two cells can mix their profiles. Keep the donor and sample identity alongside each barcode when you combine libraries.

## Meet the public blood dataset

PBMC stands for peripheral blood mononuclear cell. The 10x PBMC3k dataset in the Seurat course contains blood cells from one healthy donor. It supports learning about cell diversity within that specimen.

## Check your understanding

The diagram has three reads for CD3D in cell A. Two share the same UMI. How many distinct UMI labels do you see for that cell and gene?

### Answer

Two. A repeated UMI within cell A and CD3D contributes one label here. The same UMI text in a different cell belongs to a different count.

## Course reading

- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
- [10x Genomics · Feature barcode matrices](https://www.10xgenomics.com/support/software/cell-ranger/latest/analysis/outputs/cr-outputs-mex-matrices)
