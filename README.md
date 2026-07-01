# Education Framework Audit Kit

**Open-source tools for auditing any state's math framework against the evidence base.**

Built during [Live in the Future's investigation of California's 2023 Mathematics Framework](https://liveinthefuture.org/stories/california-math-framework-citation-fraud). We found that one professor cited herself 76 times, the framework misrepresented its own sources, and 113 of 114 federal evidence-base studies were excluded. The governance process had no mechanism to catch any of this.

These tools are designed so that parents, school board members, journalists, and AI agents can replicate this analysis for any state.

## What's Here

```
california/
  framework/        # Complete 2023 CA Math Framework (18 PDFs, 796 pages)
  analysis/         # Our analysis outputs (citation maps, evidence comparisons)

methodology/
  layer1-evidence-base.md    # Compare framework against IES What Works Clearinghouse
  layer2-citation-verify.md  # Verify cited papers say what the framework claims
  layer3-conflict-audit.md   # Investigate writing team conflicts of interest
  layer4-public-records.md   # PRA/FOIA request templates for every state

templates/
  pra-request-coi.md         # Writing team selection & conflict of interest
  pra-request-criticism.md   # Internal response to external criticism
  pra-request-timeline.md    # Comment period and vote timeline
  pra-request-financial.md   # Financial relationships
```

## Quick Start

### For AI Agents

Clone this repo and point your agent at any state's framework:

```bash
git clone https://github.com/rayhe/education-framework-audit-kit.git
cd education-framework-audit-kit
```

The California framework is already here. To audit it:

```
Read the methodology files in methodology/ for the four-layer audit approach.
Start with Layer 1 — compare california/framework/mathfwappendixb.pdf (Works Cited)
against the four IES What Works Clearinghouse practice guides.
```

### For Humans

1. Download your state's math framework (usually from the state department of education website)
2. Drop the PDFs into a new directory (e.g., `texas/framework/`)
3. Follow the methodology guides in `methodology/`
4. Use the PRA templates in `templates/` to file public records requests

## The Four Layers

| Layer | What It Does | Difficulty | Impact |
|-------|-------------|-----------|--------|
| **1. Evidence-Base Comparison** | Checks framework citations against the federal evidence base (IES WWC) | Easy — an agent does it in minutes | Tells you if your framework ignores the research |
| **2. Citation Verification** | Reads the actual cited papers and checks if the framework represents them accurately | Medium — needs paper access | Finds misrepresentations and reversals |
| **3. Conflict-of-Interest Audit** | Investigates writing team members' commercial interests | Medium — public records research | Exposes self-dealing |
| **4. Public Records Requests** | Files formal requests for internal documents | Easy to file, slow to get results | Reveals what happened behind closed doors |

## California Framework Quick Reference

The complete 2023 Mathematics Framework for California Public Schools is in `california/framework/`:

| File | Chapter | Pages |
|------|---------|-------|
| `mathfwsummary.pdf` | Summary | 10 |
| `mathfwchapter1.pdf` | Ch 1: Mathematics for All | 36 |
| `mathfwchapter2.pdf` | Ch 2: Teaching for Equity and Engagement | 38 |
| `mathframeworkch3.pdf` | Ch 3: Number Sense | 50 |
| `mathframeworkch4.pdf` | Ch 4: Exploring, Discovering, and Reasoning | 44 |
| `mathframeworkch5.pdf` | Ch 5: Mathematical Foundations for Data Science | 56 |
| `mathframeworkch6.pdf` | Ch 6: TK Through Grade Five | 103 |
| `mathframeworkch7.pdf` | Ch 7: Grades Six Through Eight | 42 |
| `mathframeworkch8.pdf` | Ch 8: High School | 64 |
| `mathframeworkch9.pdf` | Ch 9: Structuring School Experiences | 16 |
| `mathframeworkch10.pdf` | Ch 10: Supporting Educators | 35 |
| `mathframeworkch11.pdf` | Ch 11: Technology and Distance Learning | 31 |
| `mathframeworkch12.pdf` | Ch 12: Mathematics Assessment | 52 |
| `mathframeworkch13.pdf` | Ch 13: Instructional Materials | 22 |
| `mathframeworkch14.pdf` | Ch 14: Glossary | 16 |
| `mathfwappendixa2023.pdf` | Appendix A: Key Math Ideas for University Success | 8 |
| `mathfwappendixb.pdf` | Appendix B: Works Cited | 63 |
| `mathfwappendixc.pdf` | Appendix C: Vignettes | 110 |

**Total: 796 pages**

Note: CDE uses inconsistent URL naming on their website. Chapters 1–2 use `mathfwchapter{N}.pdf`, chapters 3–14 use `mathframeworkch{N}.pdf`, and Appendix A uses `mathfwappendixa2023.pdf`. We preserved the original filenames.

## Contributing

Add your state's framework and analysis. The methodology works for any state — we just started with California because that's where we live and that's where the problems were most visible.

## License

CC0 — Public Domain. Use it however you want.
