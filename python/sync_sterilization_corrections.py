"""Keep the bilingual canonical chapter aligned with referenced corrections."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    path = ROOT / 'content/chapters/translations/ch04_en.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    replacements = {
        '  - **Standard (gravity) cycle:**': r'  - **Gravity cycle:** Saturated steam at **$121^\circ\text{C}$**, about **$15\text{ psi}$ gauge** (approximately $2\text{ atm}$ absolute). The familiar $15\text{–}20$ minute teaching value is not universal. CDC specifies at least **$30$ minutes at $121^\circ\text{C}$** for wrapped healthcare supplies in a gravity sterilizer.',
        '  - **Pre-vacuum / flash cycle:**': r'  - **Pre-vacuum cycle:** Active air removal precedes steam exposure. CDC gives **$4$ minutes at $132^\circ\text{C}$** for wrapped healthcare supplies. Other cycles depend on the device and load. Pre-vacuum is not synonymous with flash/immediate-use steam sterilization (IUSS). Exposure time begins when the load reaches the specified conditions; it is not the total cycle time. Prion decontamination requires a separate protocol.',
        '   - **Autoclave tape:**': r'   - **Autoclave tape:** A chemical process indicator that changes color under manufacturer-specified conditions. Ink chemistry varies and lead-free products exist. The claim that black coloration is due to lead(II) oxide ($\text{PbO}$) is incorrect. Color change alone does not establish adequate steam penetration or sterility.',
        '3. **Biological indicator (most accurate method):**': r'3. **Biological indicator:** Spores of ***Geobacillus stearothermophilus*** are placed in a challenging load location according to the manufacturer. Incubation is usually at **$55\text{–}60^\circ\text{C}$**; activation, reading time and interpretation are product-specific. Some colorimetric products turn yellow with growth; rapid products may use fluorescence. A negative result requires a valid positive control and must be interpreted alongside physical and chemical monitoring.',
        '4. **Autoclave:**': r'4. **Autoclave:** Saturated steam; cycle selection depends on load and packaging. CDC reference for wrapped healthcare supplies: gravity **$121^\circ\text{C}$ for $30\text{ min}$**, or pre-vacuum **$132^\circ\text{C}$ for $4\text{ min}$**. Do not treat $15\text{–}20$ minutes as a universal exposure time.',
        '5. **Autoclave control:**': r'5. **Autoclave monitoring:** Physical cycle records, chemical indicators and ***G. stearothermophilus*** biological indicators are complementary. Incubate/read according to the product instructions, with a positive control; colors are not universal. Bowie–Dick tests assess air removal in pre-vacuum sterilizers.',
    }
    for section in data['sections']:
        lines = section['en'].splitlines()
        for i, line in enumerate(lines):
            for prefix, replacement in replacements.items():
                if line.startswith(prefix):
                    lines[i] = replacement
            if line.startswith('| **Autoclave** |'):
                lines[i] = r'| **Autoclave** | Protein denaturation (saturated steam) | Wrapped healthcare supplies: gravity $121^\circ\text{C}/30\text{ min}$ or pre-vacuum $132^\circ\text{C}/4\text{ min}$; validate for the load | Heat- and moisture-compatible supplies | ***G. stearothermophilus***; chemical process indicators; Bowie–Dick for air removal |'
        section['en'] = '\n'.join(lines)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('English sterilization chapter synchronized.')


if __name__ == '__main__':
    main()
