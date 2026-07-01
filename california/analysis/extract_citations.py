#!/usr/bin/env python3
"""
Extract and analyze all in-text citations from the CA 2023 Math Framework.

This script identifies parenthetical citations like (Author Year) and (Author and Author Year),
as well as narrative citations like "Author (Year)" and "Author and Author (Year)".
It builds a frequency table of all cited authors.
"""

import re
import os
import json
from collections import defaultdict, Counter

# Map files to chapter names
FILE_MAP = {
    'mathfwsummary.txt': 'Summary',
    'mathfwchapter1.txt': 'Chapter 1',
    'mathfwchapter2.txt': 'Chapter 2',
    'mathframeworkch3.txt': 'Chapter 3',
    'mathframeworkch4.txt': 'Chapter 4',
    'mathframeworkch5.txt': 'Chapter 5',
    'mathframeworkch6.txt': 'Chapter 6',
    'mathframeworkch7.txt': 'Chapter 7',
    'mathframeworkch8.txt': 'Chapter 8',
    'mathframeworkch9.txt': 'Chapter 9',
    'mathframeworkch10.txt': 'Chapter 10',
    'mathframeworkch11.txt': 'Chapter 11',
    'mathframeworkch12.txt': 'Chapter 12',
    'mathframeworkch13.txt': 'Chapter 13',
    'mathframeworkch14.txt': 'Chapter 14',
    'mathfwappendixa2023.txt': 'Appendix A',
    'mathfwappendixb.txt': 'Appendix B (Works Cited)',
    'mathfwappendixc.txt': 'Appendix C (Vignettes)',
}

# We skip Appendix B (the bibliography itself) for in-text citation counts
# but we DO analyze it separately to count unique Boaler entries
SKIP_FOR_INTEXT = {'mathfwappendixb.txt'}

def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        return f.read()

def extract_parenthetical_citations(text):
    """
    Extract parenthetical citations like:
    (Author Year), (Author and Author Year), (Author, Author, and Author Year),
    (Author et al. Year), (Author Year; Author Year), (Author Year, Year)
    Also handles page numbers: (Author Year, p. 123)
    """
    citations = []
    
    # Pattern for content inside parentheses that looks like citations
    # Match parenthesized content containing author-year patterns
    paren_pattern = r'\(([^)]{3,300})\)'
    
    for match in re.finditer(paren_pattern, text):
        content = match.group(1).strip()
        # Check if this looks like a citation (contains a 4-digit year)
        if re.search(r'\b(19|20)\d{2}[a-z]?\b', content):
            # Split on semicolons for multiple citations in one parenthetical
            parts = re.split(r'\s*;\s*', content)
            for part in parts:
                part = part.strip()
                if re.search(r'\b(19|20)\d{2}[a-z]?\b', part):
                    citations.append(('parenthetical', part, match.start()))
    
    return citations

def extract_narrative_citations(text):
    """
    Extract narrative citations like:
    Author (Year), Author and Author (Year), Author et al. (Year)
    """
    citations = []
    
    # Pattern: Capitalized name(s) followed by (year)
    # Handle: Author (Year), Author and Author (Year), Author et al. (Year)
    narrative_pattern = r'([A-Z][a-zA-Zé\-\']+(?:\s+(?:and|&)\s+[A-Z][a-zA-Zé\-\']+)?(?:\s+et\s+al\.?)?)\s*\((\d{4}[a-z]?(?:\s*,\s*\d{4}[a-z]?)*(?:\s*,\s*(?:p\.|pp\.)?\s*\d+(?:[-–]\d+)?)?)\)'
    
    for match in re.finditer(narrative_pattern, text):
        author_part = match.group(1).strip()
        year_part = match.group(2).strip()
        # Filter out non-citation matches (common words that look like names)
        skip_words = {'The', 'This', 'That', 'These', 'Those', 'When', 'Where', 
                      'While', 'Which', 'What', 'How', 'Who', 'Each', 'Every',
                      'Some', 'Many', 'Most', 'All', 'Any', 'Both', 'Few',
                      'Much', 'Such', 'Other', 'Another', 'Chapter', 'Figure',
                      'Table', 'Section', 'Page', 'Grade', 'Standard', 'Since',
                      'After', 'Before', 'During', 'Until', 'Because', 'Although',
                      'However', 'Therefore', 'Furthermore', 'Moreover', 'Thus',
                      'Indeed', 'Finally', 'First', 'Second', 'Third',
                      'Here', 'There', 'Note', 'See', 'Also'}
        if author_part.split()[0] in skip_words:
            continue
        # Must contain a valid year
        if re.search(r'\b(19|20)\d{2}\b', year_part):
            citations.append(('narrative', f"{author_part} ({year_part})", match.start()))
    
    return citations

def normalize_author(name):
    """Normalize author name for consistent counting."""
    name = name.strip()
    # Remove trailing punctuation
    name = re.sub(r'[,;:\.]$', '', name)
    # Remove "see " prefix
    name = re.sub(r'^(?:see|e\.g\.,?|cf\.?|also)\s+', '', name, flags=re.IGNORECASE)
    name = name.strip()
    return name

def extract_authors_from_citation(citation_text):
    """Extract individual author surnames from a citation string."""
    authors = []
    
    # Remove page/chapter references
    text = re.sub(r',?\s*(?:p\.|pp\.|ch\.|chapter)\s*\d+.*$', '', citation_text, flags=re.IGNORECASE)
    # Remove year(s)
    text = re.sub(r'\b(19|20)\d{2}[a-z]?\b', '', text)
    # Remove parentheses
    text = text.replace('(', '').replace(')', '')
    # Clean up
    text = re.sub(r'\s+', ' ', text).strip()
    text = re.sub(r'^[,;\s]+|[,;\s]+$', '', text)
    
    if not text:
        return authors
    
    # Split on "and", "&", ","
    parts = re.split(r'\s*(?:,\s*(?:and|&)\s*|,\s*|\s+(?:and|&)\s+)\s*', text)
    
    for part in parts:
        part = normalize_author(part)
        if part and len(part) > 1:
            # Check it looks like a name (starts with capital)
            if re.match(r'^[A-Z]', part):
                # Remove "et al" - we still count the first author
                if part.lower() in ('et al', 'et al.', 'et', 'al', 'al.'):
                    continue
                # Clean "et al." from end of name
                part = re.sub(r'\s+et\s+al\.?\s*$', '', part)
                if part:
                    authors.append(part)
    
    return authors

def count_boaler_bibliography(filepath):
    """Count unique Boaler entries in the Works Cited (Appendix B)."""
    text = read_file(filepath)
    # Look for lines starting with "Boaler"
    boaler_entries = []
    lines = text.split('\n')
    in_boaler = False
    current_entry = ''
    
    for line in lines:
        line = line.strip()
        if re.match(r'^Boaler\b', line):
            if current_entry:
                boaler_entries.append(current_entry.strip())
            current_entry = line
            in_boaler = True
        elif in_boaler:
            if re.match(r'^[A-Z]', line) and not line.startswith(' '):
                # New author entry
                boaler_entries.append(current_entry.strip())
                current_entry = ''
                in_boaler = False
            else:
                current_entry += ' ' + line
    
    if current_entry:
        boaler_entries.append(current_entry.strip())
    
    return boaler_entries

def find_boaler_dense_passages(text, chapter_name, window=500):
    """Find passages with high Boaler citation density."""
    dense_passages = []
    
    # Find all Boaler mentions
    boaler_positions = [m.start() for m in re.finditer(r'Boaler', text)]
    
    if len(boaler_positions) < 3:
        return dense_passages
    
    # Sliding window: find regions with most Boaler mentions
    for i in range(len(boaler_positions)):
        window_end = boaler_positions[i] + window
        count_in_window = sum(1 for p in boaler_positions if boaler_positions[i] <= p < window_end)
        if count_in_window >= 3:
            # Extract the passage
            start = max(0, boaler_positions[i] - 50)
            end = min(len(text), window_end + 50)
            passage = text[start:end].replace('\n', ' ')
            passage = re.sub(r'\s+', ' ', passage).strip()
            
            # Find approximate page number from text
            text_before = text[:boaler_positions[i]]
            page_markers = re.findall(r'Chapter \d+.*?(\d+)', text_before[-200:])
            page_ref = page_markers[-1] if page_markers else '?'
            
            dense_passages.append({
                'chapter': chapter_name,
                'count_in_window': count_in_window,
                'passage_preview': passage[:300] + '...' if len(passage) > 300 else passage,
                'approx_page': page_ref
            })
    
    # Deduplicate overlapping passages
    if dense_passages:
        unique = [dense_passages[0]]
        for dp in dense_passages[1:]:
            if dp['passage_preview'][:100] != unique[-1]['passage_preview'][:100]:
                unique.append(dp)
        dense_passages = unique
    
    return dense_passages

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Data structures
    all_citations = []  # (chapter, type, raw_text, position)
    author_counts = Counter()
    chapter_author_counts = defaultdict(Counter)
    chapter_citation_counts = Counter()
    boaler_by_chapter = {}
    total_intext = 0
    
    # Process each chapter
    for filename, chapter_name in sorted(FILE_MAP.items()):
        filepath = os.path.join(base_dir, filename)
        if not os.path.exists(filepath):
            print(f"WARNING: Missing file: {filename}")
            continue
        
        text = read_file(filepath)
        
        # Skip bibliography for in-text counts
        if filename in SKIP_FOR_INTEXT:
            print(f"Skipping {chapter_name} for in-text analysis (bibliography)")
            continue
        
        print(f"Processing {chapter_name} ({filename})...")
        
        # Extract citations
        parens = extract_parenthetical_citations(text)
        narratives = extract_narrative_citations(text)
        
        chapter_total = 0
        chapter_boaler = 0
        
        for ctype, raw, pos in parens + narratives:
            authors = extract_authors_from_citation(raw)
            for author in authors:
                author_counts[author] += 1
                chapter_author_counts[chapter_name][author] += 1
                if author.lower().startswith('boaler'):
                    chapter_boaler += 1
            if authors:
                chapter_total += 1
                all_citations.append((chapter_name, ctype, raw, pos, authors))
        
        chapter_citation_counts[chapter_name] = chapter_total
        boaler_by_chapter[chapter_name] = chapter_boaler
        total_intext += chapter_total
        
        print(f"  -> {chapter_total} citation instances, {chapter_boaler} citing Boaler")
    
    # Count Boaler bibliography entries
    bib_file = os.path.join(base_dir, 'mathfwappendixb.txt')
    boaler_bib_entries = []
    if os.path.exists(bib_file):
        boaler_bib_entries = count_boaler_bibliography(bib_file)
    
    # Find dense Boaler passages
    all_dense_passages = []
    for filename, chapter_name in sorted(FILE_MAP.items()):
        if filename in SKIP_FOR_INTEXT:
            continue
        filepath = os.path.join(base_dir, filename)
        if not os.path.exists(filepath):
            continue
        text = read_file(filepath)
        passages = find_boaler_dense_passages(text, chapter_name)
        all_dense_passages.extend(passages)
    
    # Count total bibliography entries
    total_bib = 0
    if os.path.exists(bib_file):
        bib_text = read_file(bib_file)
        # Count entries that start with a capital letter at beginning of line
        # (rough approximation)
        for line in bib_text.split('\n'):
            line = line.strip()
            if re.match(r'^[A-Z][a-z]', line) and re.search(r'\b(19|20)\d{2}\b', line):
                total_bib += 1
    
    # Generate report
    report = []
    report.append("# California 2023 Mathematics Framework: Primary Citation Analysis")
    report.append("")
    report.append("## Methodology")
    report.append("")
    report.append("This is an independent, primary-source citation analysis of the California 2023 Mathematics")
    report.append("Framework, performed directly from the PDF source documents downloaded from cde.ca.gov.")
    report.append("We extracted all in-text citations (both parenthetical and narrative) from every chapter")
    report.append("except Appendix B (the bibliography itself). We counted every in-text mention of each author.")
    report.append("")
    report.append("**Counting method:** Each parenthetical or narrative citation that mentions an author counts as one")
    report.append("in-text citation for that author. If the same paper is cited 5 times in a chapter, that's 5 in-text")
    report.append("citations. Multiple authors in one parenthetical (e.g., 'Author1 and Author2 2019') each get one count.")
    report.append("Semi-colon-separated citations within the same parentheses are counted as separate citations.")
    report.append("")
    report.append("**Source files analyzed:**")
    for fn, cn in sorted(FILE_MAP.items()):
        if fn not in SKIP_FOR_INTEXT:
            filepath = os.path.join(base_dir, fn)
            if os.path.exists(filepath):
                report.append(f"- {cn}: `{fn}`")
    report.append("")
    report.append("---")
    report.append("")
    
    # Summary stats
    report.append("## Summary Statistics")
    report.append("")
    report.append(f"- **Total in-text citation instances (all chapters excl. bibliography):** {total_intext}")
    report.append(f"- **Unique authors cited:** {len(author_counts)}")
    report.append(f"- **Approximate bibliography entries (Appendix B):** {total_bib}")
    boaler_total = author_counts.get('Boaler', 0)
    report.append(f"- **Total Boaler in-text citations:** {boaler_total}")
    if total_intext > 0:
        report.append(f"- **Boaler as % of all author-citations:** {boaler_total/sum(author_counts.values())*100:.1f}%")
    report.append(f"- **Unique Boaler works in bibliography:** {len(boaler_bib_entries)}")
    report.append("")
    report.append("---")
    report.append("")
    
    # Top 50 authors
    report.append("## Top 50 Most-Cited Authors (by in-text citation frequency)")
    report.append("")
    report.append("| Rank | Author | In-Text Citations | % of Total |")
    report.append("|------|--------|-------------------|------------|")
    total_author_cites = sum(author_counts.values())
    for i, (author, count) in enumerate(author_counts.most_common(50), 1):
        pct = count / total_author_cites * 100 if total_author_cites > 0 else 0
        marker = " ⚠️" if author == 'Boaler' else ""
        report.append(f"| {i} | {author}{marker} | {count} | {pct:.1f}% |")
    report.append("")
    report.append("---")
    report.append("")
    
    # Boaler chapter breakdown
    report.append("## Boaler Citations by Chapter")
    report.append("")
    report.append("| Chapter | Boaler In-Text Citations | Total Citations in Chapter | Boaler % |")
    report.append("|---------|--------------------------|---------------------------|----------|")
    for chapter_name in sorted(boaler_by_chapter.keys()):
        bc = boaler_by_chapter[chapter_name]
        tc = chapter_citation_counts[chapter_name]
        pct = bc / tc * 100 if tc > 0 else 0
        report.append(f"| {chapter_name} | {bc} | {tc} | {pct:.1f}% |")
    boaler_sum = sum(boaler_by_chapter.values())
    report.append(f"| **TOTAL** | **{boaler_sum}** | **{total_intext}** | **{boaler_sum/total_intext*100:.1f}%** |")
    report.append("")
    report.append("---")
    report.append("")
    
    # Boaler bibliography entries
    report.append("## Boaler Works in the Bibliography (Appendix B)")
    report.append("")
    report.append(f"**Total unique Boaler entries in Works Cited: {len(boaler_bib_entries)}**")
    report.append("")
    for i, entry in enumerate(boaler_bib_entries, 1):
        report.append(f"{i}. {entry[:200]}{'...' if len(entry)>200 else ''}")
    report.append("")
    report.append("---")
    report.append("")
    
    # Dense passages
    report.append("## Highest Boaler Citation Concentration Passages")
    report.append("")
    report.append("Passages where 3+ Boaler citations appear within ~500 characters:")
    report.append("")
    # Sort by concentration
    all_dense_passages.sort(key=lambda x: -x['count_in_window'])
    seen_previews = set()
    shown = 0
    for dp in all_dense_passages:
        preview_key = dp['passage_preview'][:80]
        if preview_key in seen_previews:
            continue
        seen_previews.add(preview_key)
        report.append(f"### {dp['chapter']} ({dp['count_in_window']} mentions in window)")
        report.append("")
        report.append(f"> {dp['passage_preview']}")
        report.append("")
        shown += 1
        if shown >= 15:
            break
    
    report.append("---")
    report.append("")
    
    # Other high-concentration authors analysis
    report.append("## Other Authors with High Citation Concentration")
    report.append("")
    report.append("Authors cited 15+ times (to compare with Boaler):")
    report.append("")
    report.append("| Author | Total Citations | Chapters Appearing | Is Framework Author? |")
    report.append("|--------|-----------------|--------------------|-----------------------|")
    for author, count in author_counts.most_common():
        if count < 15:
            break
        chapters_with = [ch for ch, counter in chapter_author_counts.items() if counter[author] > 0]
        # Note: we can't definitively know who's on the writing team from this data alone
        # but Boaler is known to be
        is_author = "YES (writing team)" if author == 'Boaler' else "Check required"
        report.append(f"| {author} | {count} | {len(chapters_with)} ({', '.join(sorted(chapters_with))}) | {is_author} |")
    report.append("")
    report.append("---")
    report.append("")
    
    # Conrad comparison
    report.append("## Assessment: Is Conrad's '76 Boaler self-citations' Accurate?")
    report.append("")
    report.append(f"**Our count: {boaler_total} in-text citations mentioning Boaler**")
    report.append("")
    report.append("### Possible discrepancies explained:")
    report.append("")
    report.append("1. **Counting methodology:** Conrad may have counted unique bibliography entries where Boaler")
    report.append("   is an author (checking Appendix B), vs. our count of every in-text mention. These yield")
    report.append("   different numbers.")
    report.append("2. **In-text vs bibliography:** A single Boaler paper may be cited 3-5 times across the")
    report.append("   document. Our count captures each in-text mention. Conrad's 76 might refer to unique")
    report.append("   works cited, in-text instances, or a combination.")
    report.append("3. **Co-authored works:** If Boaler is the 2nd or 3rd author on a paper, different counting")
    report.append("   methods may or may not include those.")
    report.append("4. **Vignettes (Appendix C):** Some citations appear in the classroom vignettes — these may")
    report.append("   or may not have been included in Conrad's count.")
    report.append("")
    
    # Save raw data
    raw_data = {
        'author_counts': dict(author_counts.most_common()),
        'boaler_by_chapter': boaler_by_chapter,
        'chapter_citation_counts': dict(chapter_citation_counts),
        'boaler_bib_entries': boaler_bib_entries,
        'total_intext': total_intext,
    }
    
    with open(os.path.join(base_dir, 'citation-raw-data.json'), 'w') as f:
        json.dump(raw_data, f, indent=2)
    
    report_text = '\n'.join(report)
    with open(os.path.join(base_dir, 'citation-analysis.md'), 'w') as f:
        f.write(report_text)
    
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE")
    print("="*60)
    print(f"Total in-text citation instances: {total_intext}")
    print(f"Unique authors: {len(author_counts)}")
    print(f"Boaler in-text citations: {boaler_total}")
    print(f"Boaler bibliography entries: {len(boaler_bib_entries)}")
    print(f"\nTop 10 authors:")
    for author, count in author_counts.most_common(10):
        print(f"  {author}: {count}")

if __name__ == '__main__':
    main()
