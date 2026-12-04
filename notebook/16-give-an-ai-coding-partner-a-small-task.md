# Give an AI coding partner a small task

“Vibe coding” can start with ordinary language. A short request works best when you can predict an observable result and inspect the code that produced it.

## Figure 16 · A request you can verify

> Using base R, read `data/samples.tsv`. Return one row per sample with Pasilla counts per million assigned. Write a new TSV in `results/`. Show the formula and a test for GSM461176, which should round to 906.62. Explain the changed lines.

**Caption** · Use the same specification with Python. You can compare the two outputs by sample ID.

## Put the biology in the request

Give the assistant the unit of observation, the input columns, the desired output and one expected value. Share a public example or a small invented row when your lab data are restricted. Ask it to explain the planned calculation before changing a script.

## Check one change at a time

1. Read the suggested calculation. Locate the numerator and denominator yourself.
2. Review the changed lines in a copy of the script.
3. Run the code on the known row. Check the output and the original file.
4. Ask how it handles zero totals, missing values and duplicate sample IDs.

If a check fails, send the exact error, the smallest input that reproduces it and your expected output. Keep the final script with the result. A chat transcript alone cannot rerun an analysis.

## Check your understanding

An assistant says “all tests passed.” Which check can you perform independently in under a minute?

### Answer

Calculate 22,437 ÷ 24,748,050 × 1,000,000. Run its code for GSM461176. Compare the displayed result with 906.62 and inspect where the code obtained the denominator.

## Course reading

- [GitHub · Best practices for using Copilot](https://docs.github.com/en/copilot/get-started/best-practices)
- [GitHub · Review AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)
