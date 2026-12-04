# Find a protein sequence and its record

Sequence searches start with an identity check. A gene symbol alone can refer to different organisms, protein products or database records.

## Figure 41 · Two accessions identify different records

1. **UniProt P02185** — sperm-whale myoglobin sequence
2. **RCSB PDB 1MBN** — a coordinate model of myoglobin

**Caption** · The UniProt record describes a protein. The PDB entry describes a particular structure determination.

## Find the myoglobin record

1. Open the UniProt entry for accession `P02185`.
2. Locate the protein name, organism and sequence length. Write them next to the accession.
3. Find the Sequence section. Use its FASTA view or download option.
4. Keep the FASTA header with the amino-acid sequence when you save a copy.

A FASTA record starts with a greater-than sign and a header. Subsequent lines contain the sequence. UniProtKB distinguishes reviewed entries from entries supported by automated annotation. Inspect evidence for the particular annotation you plan to use.

## Connect the sequence to a structure

The record identifies sperm-whale myoglobin. The PDB entry 1MBN provides an experimentally determined structure for this protein. Sequence length and resolved structure length may differ because of processing, construct boundaries or missing coordinates.

## Check your understanding

You found a human myoglobin entry with the same protein name. What should travel with your sequence file?

### Answer

Save the accession, organism, sequence version or retrieval date, and any isoform identifier. These fields tell your colleague which protein sequence you actually used.

## Course reading

- [EMBL-EBI Training · UniProt quick tour](https://www.ebi.ac.uk/training/online/courses/uniprot-quick-tour/)
- [UniProt · Myoglobin P02185](https://www.uniprot.org/uniprotkb/P02185/entry)
- [RCSB PDB · 1MBN structure entry](https://www.rcsb.org/structure/1MBN)
