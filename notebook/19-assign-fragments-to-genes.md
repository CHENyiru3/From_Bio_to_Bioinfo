# Assign fragments to genes

To count a gene, a program must decide which genomic feature a fragment supports. The alignment and the annotation supply different parts of that decision.

## Figure 19 · A spliced fragment can overlap two exons

![Three exons are linked on a gene model. A spliced read has two aligned blocks joined by a thin line across an intron. The gene model and reads share the same horizontal genomic position.](figures/19-1.png)

**Caption** · Thick green boxes represent exons in a schematic annotation. The joined copper blocks represent an alignment split across an intron.

## Follow one fragment

An aligner such as STAR places RNA reads on a reference genome. An RNA alignment can span a splice junction between exons. A BAM file stores the alignments. A GTF file names gene and exon intervals on a particular genome assembly.

featureCounts examines overlaps between alignments and annotated features. Its settings determine how it treats paired ends, reads compatible with several locations and fragments spanning overlapping genes. **Strandedness** describes the relationship between the sequenced read and the original RNA strand.

## Inspect the count summary

Match the genome assembly and annotation release. Then inspect the number of assigned and unassigned fragments. A sudden change across samples can indicate a reference or library-setting mismatch. Some fragments genuinely fall outside the selected features.

## Check your understanding

A paired-end fragment has two aligned mates from the same gene. How many observations should it contribute under fragment counting?

### Answer

One fragment. Counting both mates separately would change the unit. Save the counting mode with the matrix so another analyst can interpret each integer.

## Course reading

- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
- [Subread · featureCounts](https://subread.sourceforge.net/featureCounts.html)
- [IGV · Viewing alignments](https://igv.org/doc/desktop/UserGuide/tracks/alignments/viewing_alignments_basics/)
