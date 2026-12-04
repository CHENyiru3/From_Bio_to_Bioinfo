# Inspect a genomic locus in IGV

A count table tells you how many fragments were assigned. A genome viewer shows where alignments or coverage lie on the reference.

## Figure 44 · Compare features at matching coordinates

![Three exons are linked on a gene model. A spliced read has two aligned blocks joined by a thin line across an intron. The gene model and reads share the same horizontal genomic position.](figures/44-1.png)

**Caption** · This schematic shows an annotation and sample alignments at one locus. A BAM alignment file and its index must match the selected genome.

## Read the tracks together

Start IGV-Web using the link below. Select the human hg38 genome, then search for `MS4A1`. Zoom until the gene model and exon boxes are visible. A built-in annotation track can show gene structure before you load a sample.

To inspect a public alignment, load a coordinate-sorted BAM file and its matching index. Choose the reference used to align it. The Galaxy course uses fruit-fly data, which need the corresponding fly assembly. A coverage track summarizes reads at each position. Individual alignments provide more detail when you zoom in.

## Tie the view to the evidence

Record assembly, genomic interval, track identity and display scale. Autoscaled tracks can make very different signal levels look similar. Splice junctions and uneven exon coverage may explain a feature-level count.

## Check your understanding

You see the gene model but no sample coverage after searching hg38. Does that show the gene is silent?

### Answer

A gene model is an annotation. Check that you loaded a sample signal track with a matching assembly and index before interpreting an empty region.

## Course reading

- [IGV · Viewing alignments](https://igv.org/doc/desktop/UserGuide/tracks/alignments/viewing_alignments_basics/)
- [Broad Institute · IGV-Web](https://igv.org/app/)
- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
