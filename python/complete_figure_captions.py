"""Curated English captions for lecture figures with Persian-only metadata."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAPTIONS = {
    'ch05/fig_044.jpg': ('Electron microscopy', 'Electron microscopy uses electrons with shorter wavelengths than visible light to resolve bacterial ultrastructure.'),
    'ch05/fig_037.jpg': ('Phase-contrast microscopy', 'Phase-contrast microscopy improves contrast between transparent cells and their surroundings.'),
    'ch05/fig_056.jpg': ('Automated blood culture detection', 'Automated blood culture systems monitor microbial growth using signals related to metabolic activity, including carbon dioxide production.'),
    'ch07/fig_004.jpg': ('History of penicillin', 'Alexander Fleming and the discovery of penicillin in the history of antimicrobial chemotherapy.'),
    'ch07/fig_002.jpg': ('Principles of antimicrobial chemotherapy', 'Selective toxicity and interactions between antimicrobial drugs and microbial targets underpin antimicrobial chemotherapy.'),
    'ch07/fig_037.jpg': ('Chloramphenicol and protein synthesis', 'Chloramphenicol binds the bacterial 50S ribosomal subunit and inhibits peptidyl transferase activity.'),
    'ch07/fig_011.jpg': ('Antimicrobial synergy', 'Cell-wall injury caused by a beta-lactam can facilitate aminoglycoside entry and enhance bacterial killing.'),
    'ch12/fig_028.jpg': ('Poststreptococcal glomerulonephritis', 'Immune complex deposition contributes to glomerular injury after group A streptococcal pharyngitis or skin infection.'),
    'ch12/fig_016.jpg': ('Streptolysin O and ASO antibodies', 'Streptolysin O is an oxygen-labile hemolysin; antistreptolysin O antibodies provide evidence of preceding streptococcal infection.'),
    'ch12/fig_031.jpg': ('Streptococcus agalactiae', 'Group B streptococci possess a sialic-acid-containing capsule; hippurate hydrolysis and the CAMP test assist identification.'),
    'ch12/fig_002.jpg': ('Streptococcal morphology', 'Streptococci are catalase-negative Gram-positive cocci that typically occur in pairs or chains.'),
    'ch16/fig_006.jpg': ('Burkholderia pseudomallei and melioidosis', 'Burkholderia pseudomallei is a motile, aerobic Gram-negative bacillus causing melioidosis, including pulmonary and visceral abscesses.'),
}


def main():
    path = ROOT / 'python/figcaption_overrides.json'
    overrides = json.loads(path.read_text(encoding='utf-8'))
    for suffix, (title, caption) in CAPTIONS.items():
        entry = overrides.setdefault('figures/lectures/' + suffix, {})
        entry.update(tagEn=title, captionEn=caption)
    path.write_text(json.dumps(overrides, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Completed English figure captions:', len(CAPTIONS))


if __name__ == '__main__':
    main()
