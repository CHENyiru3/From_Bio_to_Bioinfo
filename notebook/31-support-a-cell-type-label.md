# Support a cell-type label

A cluster number is an algorithm’s label. A biological label needs evidence. Start with several known markers that fit the tissue.

## Figure 31 · Read two marker programs together

| Group | CD3D | CD3E | MS4A1 | CD79A |
| --- | --- | --- | --- | --- |
| A | 87% | 77% | 5% | 5% |
| B | 6% | 11% | 86% | 94% |
| C | 9% | 9% | 5% | 4% |

**Caption** · Three annotated PBMC3k groups, masked as A–C. Dot area and percentages show detection fraction. Darkness shows mean stored expression on a shared scale.

## Read marker panels across groups

In the human blood tutorial, CD3D and CD3E support a T-cell interpretation. MS4A1 and CD79A support a B-cell interpretation. LYZ with markers such as LST1 can support a myeloid identity. These patterns depend on context and cell state.

In the dot plot, larger dots mean a larger fraction of cells detected the gene. Darker fill indicates a higher average value in the processed expression matrix. A few very bright cells can raise the average while the detection fraction stays low.

## Keep uncertain labels visible

Look for agreement across markers and evidence against a proposed identity. Consider a doublet if strong lineage programs overlap within individual cells. A mixed cluster can also contain distinct singlets. Inspect the cell-level patterns to distinguish these possibilities.

## Check your understanding

The example’s group B has broad MS4A1 and CD79A detection. Which label and follow-up are defensible?

### Answer

Group B is the published B-cell group. It has 342 cells. About 86% have detected MS4A1 and 94% have detected CD79A. A is the CD4 T-cell group and C contains CD14-positive monocytes. Inspect additional markers before assigning finer subtypes.

## Course reading

- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
- [Scanpy · Preprocessing and clustering](https://scanpy.readthedocs.io/en/stable/tutorials/basics/clustering.html)
- [CELLxGENE · Processed PBMC3k example](https://github.com/chanzuckerberg/cellxgene/tree/main/example-dataset)
