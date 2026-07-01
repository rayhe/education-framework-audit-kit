# Layer 1: Evidence-Base Comparison

The fastest, most revealing test. The federal Institute of Education Sciences (IES) maintains [What Works Clearinghouse](https://ies.ed.gov/ncee/wwc/) practice guides — meta-analyses of the strongest available research on teaching specific math topics. Each guide rates its evidence as "strong," "moderate," or "minimal."

If your state's framework ignores them, that is a finding.

## The Four Practice Guides to Check

| IES Practice Guide | Year | Total Studies | Key Recommendations |
|---|---|---|---|
| [Assisting Students Struggling with Math](https://ies.ed.gov/ncee/wwc/PracticeGuide/26) | 2021 | 43 | Timed activities for fluency (**strong evidence**); systematic instruction; explicit teaching of strategies |
| [Teaching Strategies for Improving Algebra](https://ies.ed.gov/ncee/wwc/PracticeGuide/20) | 2015/2019 | 12 | Worked examples; algebraic reasoning in elementary grades; visual representations |
| [Improving Problem Solving, Grades 4–8](https://ies.ed.gov/ncee/wwc/PracticeGuide/16) | 2012 | 37 | Monitor and reflect on problem-solving; teach multiple strategies; use visual representations |
| [Effective Fractions Instruction, K–8](https://ies.ed.gov/ncee/wwc/PracticeGuide/15) | 2010 | 22 | Number lines; visual models; connect fractions to decimals and percentages |

## Instructions for Your AI Agent

Give your agent this prompt. Replace `[STATE]` with your state and provide a link to or PDF of your state's math framework.

```
I need you to compare [STATE]'s math framework against the federal IES What Works
Clearinghouse practice guides. Here is the framework: [link or PDF].

For each of the four practice guides below, count how many of the guide's cited
studies also appear in the state framework's bibliography or works cited:

1. Assisting Students Struggling with Mathematics (2021) — 43 studies
2. Teaching Strategies for Improving Algebra (2015/2019) — 12 studies
3. Improving Mathematical Problem Solving, Grades 4–8 (2012) — 37 studies
4. Developing Effective Fractions Instruction for K–8 (2010) — 22 studies

For each guide, report:
- Total studies in the guide
- Number cited by the state framework
- Overlap percentage
- Any direct contradictions (e.g., the guide recommends timed retrieval practice
  with "strong evidence" but the framework opposes timed activities)

Then check: Does the framework cite the practice guides themselves? Does it cite
any IES publications? Does the word "What Works Clearinghouse" appear anywhere
in the document?

Format as a table with a summary of contradictions.
```

## Interpreting Results

- **>50% overlap:** Your framework is engaging with the evidence base. Proceed to Layer 2 to check accuracy of representation.
- **10–50% overlap:** Selective citation. Check which recommendations are excluded and whether those exclusions have a pattern (e.g., systematically excluding studies supporting explicit instruction).
- **<10% overlap:** Your framework is functionally ignoring the federal evidence base. This is a finding. California's 2023 framework cited 1 of 114 studies (0.9%).

## California Results

California's 2023 Mathematics Framework cites **1 of 114** studies from across the four IES practice guides. The word "What Works Clearinghouse" does not appear in the document. The framework's bibliography (`california/framework/mathfwappendixb.pdf`) can be cross-referenced against the practice guides to verify this independently.
