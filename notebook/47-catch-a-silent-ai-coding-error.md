# Catch a silent AI coding error

A script can finish and still attach counts to the wrong sample. A silent error needs a test that would fail even when the output table looks tidy.

## Figure 47 · A positional join can mislabel both samples

| Row | Count input | Metadata in reversed order | Wrong positional label |
| --- | --- | --- | --- |
| 1 | GSM461176 · 22,437 | GSM461179 · treated | GSM461176 → treated |
| 2 | GSM461179 · 6,346 | GSM461176 · untreated | GSM461179 → untreated |

**Caption** · These are real sample labels and counts. We deliberately reversed the metadata order to expose a coding error.

## Give the code a difficult input

The illustrated draft pairs rows by their position. With the metadata in reverse order, it assigns the wrong condition to both samples. A check that only counts rows would pass.

Ask the assistant to show the join key, check uniqueness in each input and compare the sets of IDs. Then ask it to join on `sample`. In R, `merge(a, b, by = "sample")` joins on the key. In Python, build a dictionary keyed by sample and look up each ID. Check both sets first because some joins drop unmatched rows.

## Review the repair

Run the test twice, once in each input order. Compare outputs after sorting by sample. Each sample should keep its own label. Add a duplicated ID and confirm that the code stops with a clear message.

## Check your understanding

What request gives the assistant a concrete stopping point?

### Answer

“Match the two tables by sample ID. Reject duplicate or missing IDs. Reverse the second input and show that the sorted result stays identical. Leave both input files intact.”

## Course reading

- [GitHub · Review AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)
- [GitHub · Best practices for using Copilot](https://docs.github.com/en/copilot/get-started/best-practices)
- [Batut and colleagues · Galaxy training data, v4](https://zenodo.org/records/6457007)
