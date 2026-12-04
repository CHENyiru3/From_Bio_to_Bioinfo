# Record and rebuild an environment

A lab mate needs to know which software your analysis used. A short package recipe and an exact build list answer two different questions.

## Figure 08 · Choose a record for the next computer

| Record | What it preserves | Best use |
| --- | --- | --- |
| environment.yml | Requested tools | Solve on a colleague’s OS |
| builds.txt | Exact platform builds | Rebuild on matching hardware and OS |

**Caption** · The project recipe is portable within the platforms supported by its packages. Versions and builds can differ between solves.

## Save both records

```bash
cd ~/bio-course
conda activate bio-start
conda env export --from-history > results/requested.yml
conda list --explicit > results/builds.txt
```

The greater-than sign writes output to a file. Repeating the command replaces that output file. The history export records packages you explicitly requested. The explicit list identifies installed builds for this platform. An exported YAML may contain a machine-specific `prefix` line. Omit that line when sharing a portable copy.

## Check the recipe

Your saved `environment.yml` has no machine-specific path. To test it independently, run `conda env create -n bio-replay -f environment.yml`. Run `conda run -n bio-replay python --version`. Keep using `bio-start` for the following lessons.

## Check your understanding

A colleague runs Linux while you use macOS. Which file should they try first?

### Answer

Share `environment.yml` and the tested versions. Conda can solve that recipe for Linux. The explicit build list records packages compiled for your original platform.

## Course reading

- [Conda · Managing environments](https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html)
