# Leave a reproducible analysis note

A colleague should be able to trace a figure back to its input, rerun the analysis and judge the same comparison. Write the note while the details are still available.

## Figure 48 · A short note that can regenerate one result

| Record field | Example content |
| --- | --- |
| Source | GTN v4 · Zenodo 6457007 |
| Calculation in R | `d$cpm <- 1e6 * d$ps_count / d$assigned_total` |
| Output and unit | Seven sample IDs with their assigned-count CPM |
| Independent check | GSM461176 · 906.62 CPM |

**Caption** · Complete the note with the environment, actual versions, sample design and biological interpretation for your run.

## Keep the minimum record that explains the result

Record the dataset accession or download, the unit of observation, the contrast and the input file names. Identify the script or Galaxy history and the settings that can affect the result. List the output names, units and a small check value.

Save a versioned copy of the script. Add the environment recipe and actual software versions. In R, `sessionInfo()` records detailed version information. In Python, `python --version` and `conda list` help identify the runtime and installed packages.

## Rehearse a handoff

Ask a colleague or an AI assistant to read the note and point to the exact command that makes the figure. Run it from a new terminal in the project folder. Compare numerical values with a declared tolerance. Image files from different platforms can differ in font rendering.

## Check your understanding

The plot looks identical on another computer. Which additional check would verify the data more directly?

### Answer

Compare the sample-keyed output table, units and sample count. For this project, GSM461176 should round to 906.62 assigned-count CPM and the report should have seven sample rows.

## Course reading

- [Conda · Managing environments](https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html)
- [Galaxy Training Network · Reference-based RNA-seq](https://training.galaxyproject.org/training-material/topics/transcriptomics/tutorials/ref-based/tutorial.html)
- [GitHub · Review AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)
