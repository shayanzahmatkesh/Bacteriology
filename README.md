# Bacteriology

A bilingual (Persian/English) study portal for medical bacteriology, following the lectures of **Dr. Omid Pejand** at the School of Medicine, Semnan University of Medical Sciences (SEMUMS). This is the project the other SEMUMS course portals were modelled on.

**Live site:** https://shayanzahmatkesh.github.io/Bacteriology/

**Offline copy:** download the repository as a ZIP from GitHub (Code → Download ZIP), unzip it, and open `index.html` — or serve the folder locally (below). Flashcards, games, and the PDFs work without a connection; YouTube videos need one.

## What's inside

1. Introduction, History, and Bacterial Taxonomy
2. Bacterial Cell Structure, Staining, and Morphology
3. Bacterial Growth, Nutritional & Atmospheric Requirements, and Biofilms
4. Sterilization, Disinfection, Antisepsis, and Biocides
5. Mechanisms of Bacterial Pathogenesis and Laboratory Diagnostic Methods
6. Bacterial Genetics (Gene Transfer, Mobile Elements, Mutation, and Gene Regulation)
7. Antibiotics, Mechanisms of Action, and Antimicrobial Resistance
8. Human Normal Flora and the Microbiome
9. Enterobacteriaceae I — Escherichia coli
10. Enterobacteriaceae II — Shigella, Salmonella, Klebsiella, Proteus, Enterobacter, and Serratia
11. Staphylococci
12. Streptococci and Enterococci
13. Neisseria and Moraxella
14. Gram-Positive Bacilli (Spore-Forming and Non-Spore-Forming)
15. Vibrio and Cholera
16. Non-Fermenting Gram-Negative Bacilli
17. Fastidious Gram-Negative Bacilli — Haemophilus and Brucella
18. Mycobacteria (Mycobacterium tuberculosis, Mycobacterium leprae, and Nontuberculous Mycobacteria)
19. Chlamydiaceae (Chlamydia trachomatis, Chlamydophila pneumoniae, and Chlamydophila psittaci)

Across the 19 chapters: **118 sections, 367 captioned figures, and 472 questions** with descriptive answer keys, an exam-eve summary at the end of every chapter, 84 curated YouTube videos, spaced-repetition flashcards (SM-2), a small games room, an annotation tool for marking up the notes, and an interactive mindmap.

## Print editions

In `exports/`:

- `bacteriology_handout_fa.pdf` — the Persian handout
- `bacteriology_questions.pdf` — question bank with answer keys
- `bacteriology_articles_fa.pdf` — supplementary articles

The PDFs are typeset with the SEMUMS design studio: A4, clickable table of contents and bookmarks, studio cover, session covers, header, and footer.

## Running it locally

```bash
git clone https://github.com/shayanzahmatkesh/Bacteriology.git
cd Bacteriology
python -m http.server 8000
```

Then open `http://localhost:8000`. It is plain HTML, CSS, and JavaScript — no build step.

## Credits

- **Instructor:** Dr. Omid Pejand
- **Authors:** Shayan Zahmatkesh and Aryan Dehini
- **Course notes channel:** [@semums_med59jozve](https://t.me/semums_med59jozve)

For educational use. Please credit the authors and instructor if you reuse any part of it.
