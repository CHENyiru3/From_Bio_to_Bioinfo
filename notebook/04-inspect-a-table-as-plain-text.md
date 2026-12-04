# Inspect a table as plain text

A table is a text file when each row is on its own line and a separator marks the columns. The file extension `.tsv` means tab-separated values.

## Figure 04 · The header gives each field a name

| sample | condition | layout | ps_count | assigned_total |
| --- | --- | --- | --- | --- |
| GSM461176 | untreated | single | 22437 | 24748050 |
| GSM461177 | untreated | paired | 5782 | 8249329 |

**Caption** · The first two fruit-fly libraries from the seven-row summary below. The last two columns count fragments assigned to Pasilla and to all features, respectively.

## Make the seven-row table

From the project root, paste this entire block into the shell. The command reads the lines between the two `DATA` markers. It changes each space to a tab and writes the table to `data/samples.tsv`.

```bash
tr ' ' '\t' > data/samples.tsv <<'DATA'
sample condition layout ps_count assigned_total
GSM461176 untreated single 22437 24748050
GSM461177 untreated paired 5782 8249329
GSM461178 untreated paired 4771 8614373
GSM461179 treated single 6346 22167356
GSM461180 treated paired 1421 8434375
GSM461181 treated paired 1600 10202805
GSM461182 untreated single 8811 15022331
DATA
```

## Read the first rows

Run `head -n 3 data/samples.tsv`. Compare its output with the figure. Then run `wc -l data/samples.tsv`. Eight lines represent one header and seven samples. The values come from the seven published Galaxy feature tables.

## Check your understanding

Which column would you use to find the same sample in another file?

### Answer

Use `sample`. The accession GSM461176 identifies a study sample. Several rows share the condition `untreated`, so condition alone cannot identify it.

## Course reading

- [Software Carpentry · Pipes and Filters](https://swcarpentry.github.io/shell-novice/04-pipefilter.html)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
