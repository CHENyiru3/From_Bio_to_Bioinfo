# Audit a real multiome figure

A useful way to read a methods tutorial is to reconstruct the evidence behind one figure. Use the MS4A1 display in Signac’s paired RNA and ATAC tutorial.

## Figure 40 · Trace a display back to what was measured

1. **Coverage plot** — one locus, grouped nuclei
2. **Linked features** — MS4A1 and nearby peaks
3. **Joint graph** — RNA PCA + ATAC LSI
4. **Starting object** — two assays, paired nuclei

**Caption** · Work backward from the published figure. At each step, identify what the input represents and what assumption connects it to the output.

## Follow the published figure backward

1. Open the joint RNA and ATAC tutorial and find the MS4A1 coverage display.
2. Identify the genomic region, the cell-group labels and the separate RNA panel.
3. Scroll to the peak-link calculation. Record the genes examined there.
4. Find the joint-neighbor step. Record the input reductions for RNA and ATAC.
5. Find the QC plots. Identify one measure from each assay that could flag a poor profile.

The tutorial examines links for MS4A1 and LYZ. It uses RNA PCA and ATAC LSI to form joint neighborhoods. Its quality plots include RNA counts, ATAC counts, TSS enrichment and nucleosome signal. Use the figure captions and commands to trace the lineage of each displayed value.

For a Python route, open the muon tutorial on integrating gene expression and accessibility in 10k PBMCs. Locate its RNA and ATAC objects before looking at the combined embedding.

## Check your understanding

Write one sentence that the tutorial figure can support and name one question it leaves open.

### Answer

A cell group can show MS4A1 RNA together with accessible nearby regions. Whether one region directly regulates the gene remains open. Check the original display for the group and genomic interval before citing it.

## Course reading

- [Stuart Lab · Joint RNA and ATAC analysis](https://stuartlab.org/signac/articles/pbmc_multiomic)
- [scverse · Integrating RNA and ATAC in 10k PBMCs](https://muon-tutorials.readthedocs.io/en/latest/single-cell-rna-atac/pbmc10k/3-Multimodal-Omics-Data-Integration.html)
