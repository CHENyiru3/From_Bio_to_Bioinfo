# Inspect a protein structure

A coordinate model lets you examine spatial relationships that a linear sequence cannot show. Begin with the experimental structure of sperm-whale myoglobin, PDB 1MBN.

## Figure 45 · Heme sits inside the folded protein

![Projection of the deposited 1MBN coordinates. A green line joins successive protein alpha carbons. The heme group and its central iron are drawn in copper near the center.](figures/45-1.png)

**Caption** · Projection drawn from deposited 1MBN coordinates. Green traces the protein’s alpha carbons. Copper marks the heme group and its iron.

## Locate the heme group

1. Open the 1MBN entry at RCSB PDB. Record the experimental method and resolution.
2. Open the 3D View. In Mol*, locate the small molecule HEM.
3. Focus the viewer on HEM. Inspect the surrounding protein in the same model.
4. Connect the ligand and protein names with the UniProt record from [page 41](41-find-a-protein-sequence-and-its-record.md).

Cartoon ribbons trace the folded polypeptide. A stick representation shows individual bonds more clearly. In this entry, heme is a non-protein component that contains iron. Check the chemical component record when a three-letter ligand code is unfamiliar.

## Describe the measurement

A rendered distance depends on the selected atoms and the coordinate model. Record chain, residue, atom names and units if you measure it. The deposited model captures a structure under the reported experimental conditions.

## Check your understanding

Why is searching the amino-acid FASTA sequence for the letters HEM a poor way to locate the heme?

### Answer

HEM is a chemical component identifier in the structure. Heme is a bound cofactor. Its atoms appear in the coordinate record, outside the protein’s amino-acid sequence.

## Course reading

- [RCSB PDB · 1MBN structure entry](https://www.rcsb.org/structure/1MBN)
- [RCSB PDB-101 · Understanding PDB data](https://pdb101.rcsb.org/learn/guide-to-understanding-pdb-data/introduction)
- [RCSB PDB · Mol* viewer guide](https://www.rcsb.org/docs/3d-viewers/mol*/getting-started)
