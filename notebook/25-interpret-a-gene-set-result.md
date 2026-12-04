# Interpret a gene-set result

A list of changing genes can be hard to interpret one name at a time. Gene-set analysis asks whether a group of genes shares a pattern.

## Figure 25 · Choose the background before counting overlap

| Set | All eligible genes | Carry this term |
| --- | --- | --- |
| Background | 100 | 10 |
| Selected list | 20 | 5 |
| Random expectation for a list of 20 | 20 | 2 |

**Caption** · The expected overlap is 20 × 10/100 = 2 genes. Both observed counts and the selection process affect a term’s interpretation.

## Define the comparison

In over-representation analysis, start with a selected list, a set of genes eligible for selection and a pathway or annotation term. Compare the observed overlap with what you might expect from the eligible set. A Gene Ontology term describes a biological process, function or cellular component.

In the illustrated example, 10 of 100 eligible genes carry the term. A random selection of 20 would contain about two such genes on average. Finding five motivates a statistical test. It does not alone give a p-value. RNA-seq selection can favor longer or better-detected genes. The Galaxy course discusses this bias with goseq.

## Make the claim match the test

Report the organism, database version, background, direction of the selected list and adjusted result. Read the overlapping gene names. A term can appear because several related terms contain the same genes.

## Check your understanding

Your platform measured only 100 genes. Should all genes in the genome enter the background?

### Answer

Use genes that could actually enter the selected list under your analysis. Including unmeasured genes changes the expected overlap and can distort the conclusion.

## Course reading

- [Gene Ontology · Enrichment analysis](https://geneontology.org/docs/go-enrichment-analysis/)
- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
