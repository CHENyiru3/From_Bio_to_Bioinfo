# Interpret a BLAST protein match

BLAST searches a sequence database for local similarities. A long, well-supported match and a short perfect match can lead to different biological interpretations.

## Figure 42 · A short perfect hit can cover little of the query

![A short perfect hit can cover little of the query](figures/42-preview.png)

**Caption** · One 12-residue alignment covers 12/150 = 8% of the query. The alignment itself has 100% identity.

## Search with a public sequence

1. Open Protein BLAST at NCBI. Use the `blastp` program.
2. Use `P02185` as the query accession or paste its UniProt FASTA sequence.
3. Record the database name, search date and any organism restriction.
4. Run the search. Open a hit alignment and inspect its query span.

**Identity** is the fraction of aligned positions that match exactly. **Query coverage** describes how much of the query participates in alignments to that hit. The **E-value** estimates the number of matches with this score or better expected by chance in a search of this size. Database size and query length matter.

## Check your understanding

A hit aligns 12 of 150 query residues with 100% identity. What information should you add before inferring a similar full-length protein?

### Answer

The query coverage is only 8% in this single-alignment example. Inspect longer matches, the E-value, domain boundaries and organism context. A short motif alone has limited evidence for a shared full-length function.

## Course reading

- [NCBI · BLAST help](https://blast.ncbi.nlm.nih.gov/doc/blast-help/FAQ.html)
- [NCBI · Protein BLAST](https://blast.ncbi.nlm.nih.gov/Blast.cgi?PAGE=Proteins)
- [UniProt · Myoglobin P02185](https://www.uniprot.org/uniprotkb/P02185/entry)
