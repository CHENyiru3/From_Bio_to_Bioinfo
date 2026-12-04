# Read a FASTQ quality report

A sequencer reports a base call and a quality estimate at each read position. A FASTQ file stores these together so later tools can inspect uncertain calls.

## Figure 18 · Four lines describe one read

| FASTQ line | Example | How to read it |
| --- | --- | --- |
| 1 · identifier | @read_1 | Name for one read |
| 2 · bases | ACGTAC | Six base calls |
| 3 · separator | + | Start of the quality section |
| 4 · qualities | IIII5! | One score for each base |

**Caption** · Illustrative Phred+33 record. Its last two positions have scores 20 and 0. Inspect a file-wide quality report before making a decision.

## Decode one record

A FASTQ record has four lines. They hold a read identifier, a sequence, a separator and an encoded quality string. The sequence and quality string must have the same length. In the Phred+33 encoding, `I` means a quality score of 40. A score of 20 corresponds to an estimated error probability of 1 in 100.

## Inspect patterns across libraries

FastQC summarizes qualities, sequence composition and other properties within one file. MultiQC collects reports from many files in one view. Locate the per-base quality panel. Read from early to late read positions, then compare the same pattern across samples. The distribution matters more than a single colored flag.

## Check your understanding

One library has low quality at the ends. Which observation would help you decide whether this needs investigation?

### Answer

Compare its quality distribution, read length and downstream alignment or assignment rate with the other libraries. Record the evidence before trimming. Some RNA library protocols produce expected composition warnings.

## Course reading

- [Babraham Bioinformatics · FastQC](https://www.bioinformatics.babraham.ac.uk/projects/fastqc/)
- [Seqera · MultiQC overview](https://docs.seqera.io/multiqc)
- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
