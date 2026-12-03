---
name: citation-management
description: Comprehensive citation management for academic research. Search Google Scholar and PubMed for papers, extract accurate metadata, validate citations, and generate properly formatted BibTeX entries. This skill should be used when you need to find papers, verify citation...
---

 MIT License
metadata:
    skill-author: K-Dense Inc.
---

# Citation Management

## Overview

Manage citations systematically throughout the research and writing process. This skill provides tools and strategies for searching academic databases (Google Scholar, PubMed), extracting accurate metadata from multiple sources (CrossRef, PubMed, arXiv), validating citation information, and generating properly formatted BibTeX entries.

Critical for maintaining citation accuracy, avoiding reference errors, and ensuring reproducible research. Integrates seamlessly with the literature-review skill for comprehensive research workflows.


---

## Progressive Disclosure Reference Guide

> **Optimization Note (`agentskills.io` Progressive Disclosure):** The complete original specification (1109 lines, 100% preserved) has been moved to `references/detailed-guide.md` to prevent context dilution. Read only the specific line range needed below:

- **Citation Management** — `references/detailed-guide.md` (lines 6–7)
  - **Overview** — `references/detailed-guide.md` (lines 8–13)
  - **When to Use This Skill** — `references/detailed-guide.md` (lines 14–27)
  - **Visual Enhancement with Scientific Schematics** — `references/detailed-guide.md` (lines 28–61)
  - **Core Workflow** — `references/detailed-guide.md` (lines 62–75)
- **Search for papers on a topic** — `references/detailed-guide.md` (lines 76–80)
- **Search with year filter** — `references/detailed-guide.md` (lines 81–109)
- **Search PubMed** — `references/detailed-guide.md` (lines 110–114)
- **Search with MeSH terms and filters** — `references/detailed-guide.md` (lines 115–147)
- **Convert single DOI** — `references/detailed-guide.md` (lines 148–150)
- **Convert multiple DOIs from a file** — `references/detailed-guide.md` (lines 151–153)
- **Different output formats** — `references/detailed-guide.md` (lines 154–162)
- **Extract from DOI** — `references/detailed-guide.md` (lines 163–165)
- **Extract from PMID** — `references/detailed-guide.md` (lines 166–168)
- **Extract from arXiv ID** — `references/detailed-guide.md` (lines 169–171)
- **Extract from URL** — `references/detailed-guide.md` (lines 172–174)
- **Batch extraction from file (mixed identifiers)** — `references/detailed-guide.md` (lines 175–262)
- **Format and clean BibTeX file** — `references/detailed-guide.md` (lines 263–266)
- **Sort entries by citation key** — `references/detailed-guide.md` (lines 267–271)
- **Sort by year (newest first)** — `references/detailed-guide.md` (lines 272–277)
- **Remove duplicates** — `references/detailed-guide.md` (lines 278–282)
- **Validate and report issues** — `references/detailed-guide.md` (lines 283–304)
- **Validate BibTeX file** — `references/detailed-guide.md` (lines 305–307)
- **Validate and fix common issues** — `references/detailed-guide.md` (lines 308–312)
- **Generate detailed validation report** — `references/detailed-guide.md` (lines 313–384)
- **1. Search for papers on your topic** — `references/detailed-guide.md` (lines 385–391)
- **2. Extract DOIs from search results and convert to BibTeX** — `references/detailed-guide.md` (lines 392–396)
- **3. Add specific papers by DOI** — `references/detailed-guide.md` (lines 397–400)
- **4. Format and clean the BibTeX file** — `references/detailed-guide.md` (lines 401–407)
- **5. Validate all citations** — `references/detailed-guide.md` (lines 408–413)
- **6. Review validation report and fix any remaining issues** — `references/detailed-guide.md` (lines 414–416)
- **7. Use in your LaTeX document** — `references/detailed-guide.md` (lines 417–417)
- **\bibliography{final_references}** — `references/detailed-guide.md` (lines 418–434)
- **After completing literature review** — `references/detailed-guide.md` (lines 435–435)
- **Verify all citations in the review document** — `references/detailed-guide.md` (lines 436–438)
- **Format for specific citation style if needed** — `references/detailed-guide.md` (lines 439–444)
  - **Search Strategies** — `references/detailed-guide.md` (lines 445–495)
- **Find recent reviews on a topic** — `references/detailed-guide.md` (lines 496–498)
- **Find papers by specific author on topic** — `references/detailed-guide.md` (lines 499–501)
- **Find highly cited foundational work** — `references/detailed-guide.md` (lines 502–504)
- **Exclude surveys and focus on methods** — `references/detailed-guide.md` (lines 505–530)
- **Clinical trials on diabetes treatment published recently** — `references/detailed-guide.md` (lines 531–534)
- **Reviews on CRISPR in specific journal** — `references/detailed-guide.md` (lines 535–537)
- **Specific author's recent work** — `references/detailed-guide.md` (lines 538–550)
  - **Tools and Scripts** — `references/detailed-guide.md` (lines 551–565)
- **Basic search** — `references/detailed-guide.md` (lines 566–568)
- **Advanced search with filters** — `references/detailed-guide.md` (lines 569–576)
- **Export directly to BibTeX** — `references/detailed-guide.md` (lines 577–596)
- **Simple keyword search** — `references/detailed-guide.md` (lines 597–599)
- **Complex query with filters** — `references/detailed-guide.md` (lines 600–608)
- **Export to BibTeX** — `references/detailed-guide.md` (lines 609–628)
- **Single DOI** — `references/detailed-guide.md` (lines 629–631)
- **Single PMID** — `references/detailed-guide.md` (lines 632–634)
- **Single arXiv ID** — `references/detailed-guide.md` (lines 635–637)
- **From URL** — `references/detailed-guide.md` (lines 638–641)
- **Batch processing (file with one identifier per line)** — `references/detailed-guide.md` (lines 642–646)
- **Different output formats** — `references/detailed-guide.md` (lines 647–666)
- **Basic validation** — `references/detailed-guide.md` (lines 667–669)
- **With auto-fix** — `references/detailed-guide.md` (lines 670–674)
- **Detailed validation report** — `references/detailed-guide.md` (lines 675–679)
- **Only check DOIs** — `references/detailed-guide.md` (lines 680–698)
- **Basic formatting** — `references/detailed-guide.md` (lines 699–701)
- **Sort by year (newest first)** — `references/detailed-guide.md` (lines 702–707)
- **Remove duplicates** — `references/detailed-guide.md` (lines 708–712)
- **Complete cleanup** — `references/detailed-guide.md` (lines 713–733)
- **Single DOI** — `references/detailed-guide.md` (lines 734–736)
- **Multiple DOIs** — `references/detailed-guide.md` (lines 737–742)
- **From file (one DOI per line)** — `references/detailed-guide.md` (lines 743–745)
- **Copy to clipboard** — `references/detailed-guide.md` (lines 746–749)
  - **Best Practices** — `references/detailed-guide.md` (lines 750–837)
  - **Common Pitfalls to Avoid** — `references/detailed-guide.md` (lines 838–869)
  - **Example Workflows** — `references/detailed-guide.md` (lines 870–874)
- **Step 1: Find key papers on your topic** — `references/detailed-guide.md` (lines 875–885)
- **Step 2: Extract metadata from search results** — `references/detailed-guide.md` (lines 886–894)
- **Step 3: Add specific papers you already know** — `references/detailed-guide.md` (lines 895–898)
- **Step 4: Combine all BibTeX files** — `references/detailed-guide.md` (lines 899–901)
- **Step 5: Format and deduplicate** — `references/detailed-guide.md` (lines 902–908)
- **Step 6: Validate** — `references/detailed-guide.md` (lines 909–914)
- **Step 7: Review any issues** — `references/detailed-guide.md` (lines 915–917)
- **Step 8: Use in LaTeX** — `references/detailed-guide.md` (lines 918–918)
- *(+29 additional subsections inside `references/detailed-guide.md`)*
