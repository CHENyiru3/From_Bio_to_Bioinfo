# Normalize a cell profile

A deeply sampled cell can have more detected molecules for almost every gene. A common starting workflow scales cells to a shared total before finding patterns.

## Figure 29 · A transformation in three steps

1. **2 ÷ 1,000** — gene / cell total
2. **× 10,000** — 20 scaled units
3. **ln(1 + 20)** — about 3.04

**Caption** · This is the log-normalization used in the teaching example. Do not mix the resulting scale with integer molecule counts.

## Work through one value

Suppose one cell has 2 counts for a gene and 1,000 counts overall. Divide 2 by 1,000, multiply by 10,000, then take the natural logarithm of 1 plus the result. The scaled value is 20 and the transformed value is about 3.04. Adding one makes the logarithm defined at zero.

Highly variable genes are genes whose variation exceeds what the method expects at their average abundance. They can focus a map on informative differences. Scaling genes for PCA changes their relative contributions. Different workflows make different choices at these stages.

## Keep the raw layer

Record where raw counts and transformed values live. In the Seurat tutorial they have distinct assay layers. In AnnData, a workflow can preserve counts in a named layer before changing `X`. Inspect how the object was prepared.

## Check your understanding

Would summing log-transformed cell values give a donor’s raw molecular counts?

### Answer

No. The logarithm changes the scale. To build a raw count total for a donor and cell type, sum the original integer counts from the matching cells.

## Course reading

- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
- [Scanpy · Preprocessing and clustering](https://scanpy.readthedocs.io/en/stable/tutorials/basics/clustering.html)
