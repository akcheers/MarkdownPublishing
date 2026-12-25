# Personal finance notes

Instructions for agents working in this folder. This file is not a note, so it does not go into `index.yaml`.

## Keep figures that change in a marked section

Much of the data in these notes can change in any year: tax slabs, interest rates, contribution and deduction limits, wage ceilings, withdrawal limits, typical premiums. Keep it separate from the explanation, so it can be updated without rereading the whole note.

1. **Put these figures in one section at the end of the note**, under this exact heading. The heading is the marker that agents search for, so change only the date:

   ```markdown
   ## Yearly figures (last checked: December 2026)

   | Figure | Value | Applies to | Used in | Source |
   |---|---|---|---|---|
   | EPF interest rate | 8.25% | FY 2025-26 | EPF: Interest | [EPFO](https://www.epfindia.gov.in) |
   ```

   - **Applies to:** the financial year, quarter or start date the value is valid for.
   - **Used in:** the sections whose text or worked examples depend on the value, or "None".
   - **Source:** a link to the page that states the value, official where possible.

2. **Explain the mechanism in the body and leave the value to the table.** Write "the government sets the EPF rate each year (see Yearly figures)", not "the EPF rate is 8.25%". Where a worked example needs a real value, name the year it assumes and list the example under "Used in".

3. **Don't put stable facts in the table**, such as definitions, formulas and the reasoning behind a rule.

4. **When asked to update the figures**, search this folder for `## Yearly figures`. For each row, check the current value against a source, not from memory. Then update the value, "Applies to" and the source, and rework everything listed under "Used in". Change the "last checked" date only if every row was checked. Report any row you could not confirm.
