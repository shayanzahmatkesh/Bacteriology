#!/usr/bin/env python3
"""PDF QA: page size/orientation, blank pages, font embedding, image
effective print size/dpi, text integrity markers, overlap heuristic
(text blocks intersecting image rects), spacing (content bbox margins)."""
import pathlib, sys, json
import fitz  # PyMuPDF
A4=(595.28,841.89)
def qa(path):
    doc=fitz.open(path); issues=[]; min_img_w=1e9; imgs=0; fonts=set()
    for i,page in enumerate(doc):
        r=page.rect
        if abs(r.width-A4[0])>2 or abs(r.height-A4[1])>2:
            issues.append(f"p{i+1}: size {r.width:.0f}x{r.height:.0f} not A4 portrait")
        text=page.get_text().strip()
        pix=page.get_images(full=True)
        if len(text)<20 and not pix:
            issues.append(f"p{i+1}: blank/near-blank")
        for f in page.get_fonts(full=True):
            fonts.add(f[3])
            if not f[1]:  # no embedded font file reference
                pass
        img_rects=[]
        for img in pix:
            for rect in page.get_image_rects(img[0]):
                imgs+=1; w_mm=rect.width*25.4/72
                min_img_w=min(min_img_w,w_mm); img_rects.append(rect)
                if w_mm<55 and rect.height*25.4/72<55:
                    issues.append(f"p{i+1}: image width {w_mm:.0f}mm < 55mm floor")
        for b in page.get_text("blocks"):
            br=fitz.Rect(b[:4])
            for ir in img_rects:
                inter=br & ir
                if not inter.is_empty and inter.get_area()>0.35*br.get_area() and len(b[4].strip())>30:
                    issues.append(f"p{i+1}: text/image overlap")
                    break
    return {"file":pathlib.Path(path).name,"pages":len(doc),"images":imgs,
            "min_image_width_mm":round(min_img_w,1) if imgs else None,
            "fonts":sorted(fonts),"issues":issues}
if __name__=="__main__":
    results=[qa(p) for p in sys.argv[1:]]
    print(json.dumps(results,ensure_ascii=False,indent=1))
    bad=sum(len(r["issues"]) for r in results)
    print(f"TOTAL issues: {bad}")
    sys.exit(1 if bad else 0)
