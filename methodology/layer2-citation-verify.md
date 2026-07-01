# Layer 2: Citation Verification

This is what Stanford's Brian Conrad did for California's framework. It is labor-intensive for a human but straightforward for an AI agent: take each cited paper, read the relevant sections, and check whether the framework's characterization matches what the paper actually says.

## Instructions for Your AI Agent

```
I need you to verify citations in [STATE]'s math framework. Here is the framework:
[link or PDF].

For each chapter, identify every in-text citation where the framework uses a study
to support a specific policy recommendation (e.g., "Research shows that..." or
"Studies have found that..."). For each such citation:

1. Find the original paper (use the bibliography/works cited)
2. Read the relevant section of the paper
3. Compare the framework's characterization to what the paper actually says
4. Score the citation:
   - ACCURATE: The framework fairly represents the paper's findings
   - OVERSTATED: The framework claims more than the paper supports
   - MISREPRESENTED: The framework says the paper found something it did not find
   - REVERSED: The framework claims the paper supports X, but the paper actually
     found the opposite
   - UNVERIFIABLE: Cannot access the paper to check

Report each misrepresented or reversed citation with:
- Page/section in the framework
- The framework's claim
- What the paper actually says (with page numbers)
- The paper's own stated limitations

Prioritize citations used to justify the framework's most consequential
recommendations: standard algorithm timing, fluency definitions,
tracking/de-tracking, and acceleration policies.
```

## Red Flags to Watch For

### Self-Citation Concentration
Count how many times each writing team member's own work is cited. In California, one author was cited 76 times out of ~400 total references. Any single author exceeding 10% of total citations in a document they helped write is a red flag.

### Conference Paper Substitution
Citing a conference presentation or working paper when a peer-reviewed study on the same topic reached a different conclusion.

### Limitations Laundering
Citing a study's findings while omitting the study's own stated limitations (e.g., "cannot be generalized beyond this sample").

### Temporal Mismatch
Citing decades-old studies for claims about current practice when more recent studies exist on the same topic.

### "Studies Show" with No Citation
Framework text asserting research support without any citation at all. Count these instances — they are often the framework's most consequential claims.

## Self-Citation Analysis Prompt

```
Count every in-text citation in the framework. For each unique author, count:
1. How many times their work is cited in the body text
2. How many unique works they have in the bibliography
3. Whether they are a member of the writing team or advisory committee

Sort by frequency. Report the top 20 most-cited authors and flag any who are
on the writing team.

Then calculate: What percentage of all in-text citations reference work by
writing team members? Compare to the percentage of bibliography entries by
writing team members.
```
