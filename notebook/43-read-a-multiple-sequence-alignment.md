# Read a multiple sequence alignment

A multiple sequence alignment proposes corresponding positions among several sequences. A column is a hypothesis about correspondence.

## Figure 43 · Alignment columns can include a gap

| Column | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| A | M | A | T | K | G | L |
| B | M | – | T | K | G | L |
| C | M | S | T | R | G | L |

**Caption** · Invented short protein fragments. At column 4, A and B have K while C has R. Column 2 contains a gap in B.

## Compare related proteins

Select several related, reviewed myoglobin sequences from different species in UniProt. Save them together as FASTA with distinctive headers. Submit the protein sequences to EMBL-EBI’s Clustal Omega. Open the aligned output in Jalview or its alignment viewer.

Read down an alignment column. A shared amino acid suggests conservation in that set. A dash is a gap inserted by the alignment algorithm. A gap does not by itself identify which lineage gained or lost residues. Check poorly aligned ends and regions containing many gaps.

## Follow a residue

A sequence position counts actual residues. An alignment column includes inserted gaps. Count only non-gap characters in the sequence of interest when translating a column into its sequence position. Use an annotated record before assigning a functional role.

## Check your understanding

In the teaching alignment, what residue occupies column 4 of sequence B? What is its position in that ungapped sequence?

### Answer

It is lysine (K). It is residue 3 in sequence B because the gap in column 2 consumes an alignment column but no sequence residue.

## Course reading

- [EMBL-EBI · Clustal Omega](https://www.ebi.ac.uk/jdispatcher/msa/clustalo)
- [Jalview · Alignment viewer documentation](https://www.jalview.org/help/html/)
- [EMBL-EBI Training · UniProt quick tour](https://www.ebi.ac.uk/training/online/courses/uniprot-quick-tour/)
