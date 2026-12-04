# Navigate the PBMC3k tutorials

Seurat in R and Scanpy in Python both have a worked PBMC3k course. You can follow their published figures now and run the full workflows when ready.

## Figure 33 · Locate cells and genes in each object

```r
library(Seurat)
m <- Read10X("filtered_gene_bc_matrices/hg19")
print(dim(m))  # features, cells
```

```python
import scanpy as sc
a = sc.read_10x_mtx("filtered_gene_bc_matrices/hg19",
                    var_names="gene_symbols")
print(a.shape)  # cells, features
```

**Caption** · Point both readers at the same extracted legacy 10x matrix folder. Dimensions can change after filtering.

## Trace a shared biological question

1. Open Seurat’s guided tutorial. Find the first printed object and its feature and cell counts.
2. Find the QC violin plots. Read the labels for molecules, detected genes and mitochondrial fraction.
3. Locate the marker table and the labeled map. Trace MS4A1 from the data to the proposed B-cell label.
4. Open Scanpy’s PBMC3k tutorial. Locate its filtering, neighbor graph and marker-ranking steps.

The Seurat starting object shown after its initial feature and cell filters has 13,714 features and 2,700 cells. Scanpy displays observations before variables. The tutorials use different preprocessing choices. Record the stage at which each dimension was reported.

## Try the first real-object commands

The snippets above are entry points for the full tutorials. Download the raw PBMC3k gene-barcode matrix through the tutorial and extract it. Run each snippet from the folder containing `filtered_gene_bc_matrices` with the corresponding tutorial software installed.

## Check your understanding

How can the two workflows agree on a broad lineage while giving it different cluster numbers?

### Answer

Cluster numbers are arbitrary identifiers. Compare marker patterns and the biological interpretation at matching stages. A number from one run has no fixed correspondence to a number in another.

## Course reading

- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
- [Scanpy · PBMC3k worked tutorial](https://scanpy.readthedocs.io/en/stable/tutorials/basics/clustering-2017.html)
- [Scanpy · Preprocessing and clustering](https://scanpy.readthedocs.io/en/stable/tutorials/basics/clustering.html)
