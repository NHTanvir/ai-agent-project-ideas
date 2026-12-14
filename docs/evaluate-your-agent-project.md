# How do I evaluate my AI agent project?

Use the **Done when** section of the idea as the acceptance test, then add a small labelled set.

## Four checks that fit almost every idea

1. **Task checks.** Run the agent on 20 examples where you know the right answer. Report how many it got right, per category.
2. **Evidence checks.** Every claim in the output should point to a quote, a line or a number from the input. Test this in code where you can.
3. **Refusal checks.** Give it inputs it should not answer, such as an out-of-scope question, and check that it says so.
4. **Safety checks.** Confirm it cannot do what it must never do: write outside its folder, send a message, run a command that is not on the list.

## Do the arithmetic in code

Totals, dates and counts should come from code. Let the model write the explanation around numbers your code computed, then check that each number in the text appears in the computed output.

## Report results honestly

Keep failures in the report. A table with 17 of 20 correct and the three failures is more useful than an average.
