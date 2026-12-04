# Read a neighborhood map

A two-dimensional map can reveal groups of similar cells. The route from the expression matrix to the map determines what “nearby” means.

## Figure 30 · Change the overlay on a real cell map

**B-cell annotation**

![Published PBMC3k UMAP with 2,638 cells. The 342 cells with a supplied B-cell annotation form a mostly compact neighborhood.](figures/30-1.png)

**MS4A1 detection**

![Published PBMC3k UMAP with 2,638 cells. MS4A1 detection concentrates in the B-cell neighborhood with some positive cells elsewhere.](figures/30-2.png)

**Caption** · The 2,638 filtered PBMC3k cells keep their published UMAP coordinates in both views. Labels come from the archived example.

## Follow the route

PCA summarizes variation across selected genes. A neighbor graph connects cells that are similar across the chosen components. A clustering algorithm finds groups with many internal connections. The resolution setting affects how finely the algorithm divides the graph.

UMAP draws a two-dimensional view of neighborhoods. Each dot represents a cell. Axes have no direct biological units. Nearby cells can share expression profiles, but the spacing between distant islands is a poor ruler for measuring biological difference. An apparent path through a map also does not establish a developmental trajectory.

## Ask what else organizes the map

Color the same cells by marker expression, sample, and QC metrics. A cluster dominated by one library deserves investigation. A different random seed can change the layout while preserving many local relationships.

Switch between the overlays. Find the cells labeled B cells and inspect MS4A1 detection at the same coordinates. For a full analysis, follow the Seurat or Scanpy tutorial in the course reading.

## Check your understanding

If a cluster is renamed “B cell,” do its coordinates move?

### Answer

A label alone changes the annotation. It does not recompute the neighbor graph or the coordinates. Validate the label with marker evidence, sample context and reference knowledge.

## Course reading

- [Satija Lab · Seurat PBMC3k guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html)
- [Scanpy · PBMC3k worked tutorial](https://scanpy.readthedocs.io/en/stable/tutorials/basics/clustering-2017.html)
- [CELLxGENE · Processed PBMC3k example](https://github.com/chanzuckerberg/cellxgene/tree/main/example-dataset)
