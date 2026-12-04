# Ask a question with a pipe

How many libraries used paired-end sequencing? Three small shell tools can answer this question before you open a statistics program.

## Figure 05 · From seven rows to two groups

1. **Select** — cut out layout
2. **Skip** — remove header
3. **Sort** — group alike
4. **Count** — 4 paired · 3 single

**Caption** · Intermediate output is inspectable at every stage. Sorting first makes all copies of each layout adjacent.

## Read the command from left to right

```bash
cut -f3 data/samples.tsv | tail -n +2 | sort | uniq -c
```

`cut -f3` takes the third tab-separated field. `tail -n +2` starts at the second line, after the header. `sort` puts matching values next to each other. `uniq -c` counts each consecutive group. A vertical bar passes the output on its left to the command on its right.

First run only `cut -f3 data/samples.tsv`. Extend the command one stage at a time. If a count looks surprising, the intermediate output shows where it changed.

## Check your understanding

Change `-f3` to `-f2`. Which biological groups appear, and how many samples belong to each?

### Answer

There are three treated and four untreated samples. With the original third field, there are four paired-end and three single-end libraries. A library is the prepared material that the instrument sequences.

## Course reading

- [Software Carpentry · Pipes and Filters](https://swcarpentry.github.io/shell-novice/04-pipefilter.html)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
