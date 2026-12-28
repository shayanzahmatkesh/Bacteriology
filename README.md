# Medical Bacteriology

A bilingual (Persian/English) study portal for medical bacteriology, following the lectures of **Dr. Omid Pajand**, Department of Microbiology, School of Medicine, Semnan University of Medical Sciences (SEMUMS).

**Live site:** https://shayanzahmatkesh.github.io/Bacteriology/

The scope is deliberately strict: the portal covers the 19 chapters Dr. Pajand actually taught, in his order. Topics outside the course — mycoplasma, spirochetes, rickettsiae, non-spore-forming anaerobes — were left out on purpose, so what you study here matches what was covered in class.

## Chapters

Foundations first (history and taxonomy, cell structure and staining, growth and biofilms, sterilization and biocides, mechanisms of pathogenicity, bacterial genetics, antibiotics, normal flora), then the organisms: Enterobacteriaceae I–II, *Staphylococcus*, *Streptococcus* and *Enterococcus*, *Neisseria* and *Moraxella*, Gram-positive bacilli, *Vibrio* / *Campylobacter* / *Helicobacter*, *Pseudomonas* / *Burkholderia* / *Acinetobacter*, fastidious Gram-negative bacilli, *Mycobacterium*, and Chlamydiaceae.

## Study tools

- **571 basic-science questions** with full explanations, also available as SM-2 flashcards inside the site — no Anki deck to maintain separately.
- **267 figures**, taken only from the instructor's slides and notes, each referenced from the text as `(Figure X)` and compressed so the site stays usable on a slow connection.
- **The three papers from class** (`articles.html`): full Persian translation next to the English text, the original PDFs, and a print-ready Persian translation (`exports/bacteriology_articles_fa.pdf`, 11 pp.).
- **Print editions:** a complete 19-chapter handout (207 pp.) and one PDF per chapter in `exports/chapters/`, for anyone who studies better on paper.
- Exam-eve summaries and an interactive mindmap for last-night review.

## Running it locally

No build step. Clone the repository and serve the folder:

```bash
git clone https://github.com/shayanzahmatkesh/Bacteriology.git
cd Bacteriology
python -m http.server 8000
```

Open `http://localhost:8000`. The `python/` and `scripts/` folders hold the utilities used to extract figures and generate the print editions; they are not needed to read the site.

## Credits

- **Instructor:** Dr. Omid Pajand
- **Author:** Shayan Zahmatkesh
- **Course notes channel:** [@semums_med59jozve](https://t.me/semums_med59jozve)

For educational use. Please credit the author and instructor if you reuse any part of it.
