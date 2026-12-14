#!/usr/bin/env python3
"""Build Array V43 review-only package from pinned sources. No inference or submission."""
import re, json, shutil, subprocess, sys, hashlib, zipfile, math
from pathlib import Path
import fitz, pypandoc
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image, ImageDraw

root=Path(__file__).resolve().parents[1]
a=root/"submissions/array"
r=root/"submissions/results-in-engineering"
out=Path(sys.argv[1]).resolve(); out.mkdir(parents=True,exist_ok=False)
pkg=out/"package";pkg.mkdir()
art=pkg/"Figures";art.mkdir()
pdfs=pkg/"PDF_Proofs";pdfs.mkdir()
internal=pkg/"Internal_Review";internal.mkdir()
raster=out/"raster";raster.mkdir()
def gitblob(p):
    b=p.read_bytes()
    return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):p.write_text(s,encoding="utf-8")
pins={
"Manuscript":(a/"ARRAY_MANUSCRIPT_V43_06A_NUMERIC_STYLE_WORKING_2026-12-15.md","824fe8e5b3d95a48cc25550cccf5dc21635c6f31",False,6,4),
"Supplement_S1":(a/"ARRAY_SUPPLEMENT_V43_02_S1_WORKING_2026-12-10.md","cb6b0f88bf828607c71bb0111bb1fb2f56a6f4f3",True,2,10),
"Supplement_S2":(a/"ARRAY_SUPPLEMENT_V43_02_S2_WORKING_2026-12-10.md","367c91d98af324a184730a94258f83f0d29be2cb",True,7,0),
"Cover_Letter":(a/"ARRAY_COVER_LETTER_V43_02_WORKING_2026-12-10.md","337a929a5bb7ebfeeea32a4c324536372687bd93",False,0,0),
"Highlights":(a/"ARRAY_HIGHLIGHTS_V43_02_WORKING_2026-12-10.md","736a0c79665e07a3f2522c61d020337ac2b90b44",False,0,0),
"Title_Page":(r/"RINENG_TITLE_PAGE_V40_WORKING_UNSIGNED_2026-11-24.md","a0ae77294eddbc673d648772ac7bf8c3ce271f1d",False,0,0)}
for k,(p,h,*_) in pins.items():assert gitblob(p)==h,(k,gitblob(p),h)
figpins={
"Figure_1":"29c7f05588d62d52818ec304974aef5d1827451f","Figure_2":"f166243eb82d22037d6390b2ff77575d503491b7","Figure_3":"a1202e86745d6df89bac0c66330baafc180f2667","Figure_4":"37d1d8dfff737256fd1b511de264b2e3218d8820",
"Figure_S1":"a5a7bc0cc30d7b1f8113f507d8e0ad688470d740","Figure_S2":"c9ee8826f1d1b1470122ae15623c184838d37b12","Figure_S3":"b6f0250f226fd8703053437a3884c5036bcb9bde","Figure_S4":"cd73dddac5dd5c0330baa9cc8ab76c9e84480590","Figure_S5":"49391c3f5e5762a5437a2d92ce0af2178f2ffdc7","Figure_S6":"e2448a47a4825d953c5eb7dab61edae702612d35","Figure_S7":"901f128a8a58cb61cee52c386378f5dc3fce7749","Figure_S8":"849a94460724e823c2eb73c2a9c897ca45109762","Figure_S9":"3d54e848dde8e84b6950740c0dbb4fe59dd2bbd0","Figure_S10":"f20954f0e1afec0648f9ca7578e1992c2ab3c7e7"}
for n,h in figpins.items():
    p=r/"artwork-publication/r5"/(n+".pdf")
    assert gitblob(p)==h,n
    with fitz.open(p) as d:
        assert len(d)==1 and not d[0].get_images(full=True),n
        d[0].get_pixmap(dpi=350,alpha=False).save(raster/(n+".png"))
    shutil.copyfile(p,art/p.name)
    assert sha(p)==sha(art/p.name)
original={k:v[0].read_text(encoding="utf8") for k,v in pins.items()}
texts=original.copy()
markers=[]
def remove_markers(s):
    pattern=r"\s*(?:\*\*)?\[(?:RELEASE GATE|FINAL CHECK REQUIRED|FINAL AUTHOR PROOF):[^\]]*\](?:\*\*)?"
    def f(m):
        markers.append(m[0].strip());return ""
    return re.sub(pattern,f,s)
m=remove_markers(texts["Manuscript"])
m=re.sub(r"^\*V43-02 Array working source[^\n]*\*\n","",m,flags=re.M)
# Remove only the operational instruction; keep the declared support.
m=m.replace(" and must also be entered in the publisher's declaration-of-interests workflow as applicable","")
texts["Manuscript"]=m
texts["Title_Page"]=re.sub(r"<!--[\s\S]*?-->","",texts["Title_Page"]).replace(", P.O. Box 6803","")
cover=texts["Cover_Letter"]
if "\n---\n" in cover:
    cover,sep,tail=cover.partition("\n---\n")
    if tail.strip(): markers.append(tail.strip())
texts["Cover_Letter"]=re.sub(r"^# Cover letter.*$","# Cover letter — Array",cover,count=1,flags=re.M)
s1=texts["Supplement_S1"]
for ln in s1.splitlines():
    if ln.startswith("**Status:**"):
        markers.append(ln);s1=s1.replace(ln+"\n","")
texts["Supplement_S1"]=s1
# Preserve scientific result tables and equations; only the novelty-comparison table and bibliography are expanded.
rows=lambda x:[l for l in x.splitlines() if l.startswith("|")]
tables=lambda x:re.findall(r"(?m)(?:^\|.*\n)+",x)
eq=lambda x:re.findall(r"^\$\$\n[\s\S]*?\n\$\$",x,re.M)
for k in ("Supplement_S1","Supplement_S2"):assert rows(texts[k])==rows(original[k])
assert tables(m)[1:]==tables(original["Manuscript"])[1:]
assert eq(m)==eq(original["Manuscript"]) and len(eq(m))==7
old_refs=original["Manuscript"].split("## References\n")[1].strip().split("\n\n")
new_refs=m.split("## References\n")[1].strip().split("\n\n")
assert all(r in new_refs for r in old_refs)
assert len(new_refs)==24,(len(new_refs),new_refs[-4:])
assert [int(re.match(r"^\[(\d+)\]",x).group(1)) for x in new_refs]==list(range(1,25))
body_part=m.split("## References\n")[0]
assert not re.search(r"\b[A-Z][A-Za-z-]+(?:\s+(?:et al\.|and\s+[A-Z][A-Za-z-]+|&\s*[A-Z][A-Za-z-]+))?\s*\(\d{4}[a-z]?\)",body_part)
cited=set()
for token in re.findall(r"\[([0-9,–-]+)\]",body_part):
    for segment in token.split(","):
        if "–" in segment or "-" in segment:
            lo,hi=map(int,re.split(r"[–-]",segment))
            cited.update(range(lo,hi+1))
        else:
            cited.add(int(segment))
assert (cited-{0})==set(range(1,25)),sorted(cited)
assert m.split("\n")[0]==original["Manuscript"].split("\n")[0]
assert "this manuscript has not been submitted to another journal" not in m
hi=[l[2:] for l in texts["Highlights"].splitlines() if l.startswith("- ")]
assert len(hi)==5 and max(map(len,hi))<=85
# Reuse declarations verbatim from current manuscript. Not a publisher-generated or signed form.
decl=m.split("## Declarations and availability\n")[1].split("## Supplementary material")[0]
ai=m.split("## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process\n")[1].split("## References")[0]
texts["Declarations"]="# Author declarations — review copy\n\n"+decl+"\n## Generative AI disclosure\n\n"+ai
texts["Competing_Interests"]="# Declaration of competing interests — review copy\n\n"+next(l for l in decl.splitlines() if l.startswith("**Declaration of competing interests:**"))+"\n\n"+next(l for l in decl.splitlines() if l.startswith("**Funding:**"))+"\n\nNot a signed or publisher-generated declaration. Complete the applicable submission form after author review.\n"
ref=root/"exports/RINENG_V38C_Manuscript_v0.3_2026-11-23.docx"
stats={}
for name,md in texts.items():
    landscape,nt,ni=pins[name][2:] if name in pins else (False,0,0)
    text,count=re.subn(r"!\[([^\]]*)\]\(\.\./results-in-engineering/artwork-publication/r5/(Figure_(?:[1-4]|S(?:10|[1-9])))\.pdf\)",lambda x:f"![{x[1]}]({raster}/{x[2]}.png)",md)
    assert count==ni,(name,count)
    path=pkg/(name+".docx")
    pypandoc.convert_text(text,"docx",format="markdown+tex_math_dollars",outputfile=str(path),extra_args=["--standalone","--reference-doc="+str(ref)])
    d=Document(path)
    d.core_properties.title=name+" — V43-06A review candidate"
    d.core_properties.author="Ezzaldeen Al-Tayar"
    for sec in d.sections:
        sec.orientation=WD_ORIENT.LANDSCAPE if landscape else WD_ORIENT.PORTRAIT
        sec.page_width=Inches(11.69 if landscape else 8.27);sec.page_height=Inches(8.27 if landscape else 11.69)
        if name=="Cover_Letter":
            sec.left_margin=sec.right_margin=Inches(.72)
            sec.top_margin=sec.bottom_margin=Inches(.62)
        else:
            sec.left_margin=sec.right_margin=Inches(.7 if landscape else .85)
            sec.top_margin=sec.bottom_margin=Inches(.75)
        hp=sec.header.paragraphs[0];hp.text="Array | V43-06A | AUTHOR REVIEW — NOT FOR SUBMISSION"
        for run in hp.runs:run.font.size=Pt(9)
        sec.footer.paragraphs[0].clear()
    paragraphs=list(d.paragraphs)
    for i,p in enumerate(paragraphs):
        if p._p.xpath(".//a:blip"):
            p.paragraph_format.keep_with_next=True
            if i+1<len(paragraphs):
                paragraphs[i+1].paragraph_format.keep_together=True
        if name=="Cover_Letter":
            p.paragraph_format.space_after=Pt(3)
            p.paragraph_format.line_spacing=1.0
            for run in p.runs:run.font.size=Pt(10)
    if name=="Manuscript":
        in_refs=False
        for p in paragraphs:
            if p.text.strip()=="References":
                in_refs=True
                continue
            if in_refs:
                p.paragraph_format.space_after=Pt(2)
                p.paragraph_format.line_spacing=1.0
                p.paragraph_format.left_indent=Inches(.22)
                p.paragraph_format.first_line_indent=Inches(-.22)
                p.paragraph_format.keep_together=True
                for run in p.runs:run.font.size=Pt(9)
    for t in d.tables:
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for run in p.runs:run.font.size=Pt(9)
    assert len(d.tables)==nt and len(d.inline_shapes)==ni,(name,len(d.tables),len(d.inline_shapes))
    d.save(path)
    subprocess.run([sys.executable,str(root/"tools/v40_word_export_qa.py"),str(path)]+(["--main"] if name=="Manuscript" else []),check=True)
    stats[name]={"tables":nt,"embedded_figures":ni}
subprocess.run(["libreoffice","-env:UserInstallation=file:///tmp/v43_array_review_lo","--headless","--convert-to","pdf","--outdir",str(pdfs),*[str(p) for p in pkg.glob("*.docx")]],check=True)
assert len(list(pdfs.glob("*.pdf")))==len(texts)
for p in pdfs.glob("*.pdf"):
    with fitz.open(p) as doc:
        t="\n".join(pg.get_text() for pg in doc)
        assert len(doc)>0 and len(t)>80,p.name
        if p.stem=="Manuscript":
            for token in ("0.8706","0.6490","0.5197","0.5459","0.6709","10.5281/zenodo.24489644","BODEM","D-CRISP","IntegraXAI","Zieni et al.","[1]","[24]","Reference (number)"):assert token in t,token
            assert "Al-Tayar et al., 2025a" not in t
            assert r"\frac" not in t
            f4=[pg for pg in doc if "Figure 4. Proposed human-supervised PPE inspection workflow" in pg.get_text()]
            assert len(f4)==1 and len(f4[0].get_images(full=True))>=1,"Figure 4 and its caption must share a page"
            assert not any(x in t for x in ("[RELEASE GATE:","[FINAL CHECK REQUIRED:","[FINAL AUTHOR PROOF:"))
        if p.stem=="Cover_Letter":
            assert len(doc)==1,("Cover letter must be one page",len(doc))
            norm=" ".join(t.split())
            assert "48 eligible target detections" in norm and "45 produced estimable" in norm
            assert "Internal release gate" not in t
        if p.stem=="Supplement_S1":
            assert not any(x in t for x in ("Publication artwork note","Archive and release note","nested duplicate figure-PDF","V27","final author and full document proof approval","Confirm the journal's actual supplementary"))
        o=0
        for pg in doc:
            pix=pg.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False)
            assert pix.width>100 and pix.height>100
            for b in pg.get_text("dict")["blocks"]:
                for l in b.get("lines",[]):
                    for sp in l["spans"]:
                        if sp["text"].strip() and not (fitz.Rect(sp["bbox"]) in pg.rect+(-2,-2,2,2)):o+=1
        stats[p.stem].update(pages=len(doc),out_of_page_text_spans=o)
        thumbs=[]
        for page_no,pg in enumerate(doc,1):
            pix=pg.get_pixmap(dpi=72,alpha=False)
            im=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
            im.thumbnail((250,340))
            tile=Image.new("RGB",(270,370),"white")
            tile.paste(im,((270-im.width)//2,20))
            ImageDraw.Draw(tile).text((8,4),f"{p.stem} — p.{page_no}",fill="black")
            thumbs.append(tile)
        cols=3;rows_n=math.ceil(len(thumbs)/cols)
        sheet=Image.new("RGB",(cols*270,rows_n*370),(225,225,225))
        for idx,im in enumerate(thumbs):sheet.paste(im,((idx%cols)*270,(idx//cols)*370))
        sheet.save(internal/("CONTACT_"+p.stem+".jpg"),quality=88)
write(internal/"READ_FIRST.md", """# V43-06A — Array author-review package
Not approved for submission. Uses the frozen V43-02 scientific text, the two supplements, title metadata, and byte-identical R5 vector artwork. Word embeds raster previews of original PDFs; separate originals are supplied. Numbered citations and reference list are prepared in first-citation order based on current Array 2026 articles; exact Guide for Authors and portal confirmation remain pending. No new model calls, retraining, raw photos, or Zenodo action.
Editorial release markers are retained only in this internal checklist. The revised related-work section adds BODEM, D-CRISP, IntegraXAI and the recent detection-loss metric chapter; no direct comparator or new experiment is claimed. S1 no longer contains artwork-production, archive-release or journal-formatting instructions. The separate declarations are unsigned working copies, not publisher-generated forms. Figure/caption and one-page cover-letter layout are checked automatically; page-by-page visual inspection remains a separate gate.
Open: applicable rights and ethics evidence (L1 narrative stays closed), exact transferred files and Array guide/portal, final author proof including AI-assisted work and conceptual Figure 4, final page-by-page visual inspection, then Zenodo verification last, followed by GO/NO-GO. Do not upload this package or internal files as final submission. 
## Relocated internal markers
"""+ "\n\n".join(markers)+"\n")
report={"status":"REVIEW_ONLY_AUTOMATED_CHECKS_NOT_VISUAL_APPROVAL","source_commit":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),"source_blobs":{k:v[1] for k,v in pins.items()},"figures":{k:{"git_blob":v,"sha256":sha(art/(k+".pdf"))} for k,v in figpins.items()},"documents":stats,"tables_unchanged":True,"equations_unchanged":True,"existing_references_preserved":True,"new_references_added":4,"references":24,"display_equations":7,"manual_visual_review":"PENDING_CONTACT_SHEET_INSPECTION","reference_layout":"9pt provisional with hanging indent; confirm final style against Array portal","reference_style":"numbered first-citation order, supported by recent Array 2026 articles; official Guide/portal confirmation pending","highlights_lengths":list(map(len,hi)),"new_model_calls":0,"zenodo_deferred":True}
write(internal/"QA_REPORT.json",json.dumps(report,indent=2)+"\n")
write(pkg/"SHA256SUMS.txt","".join(f"{sha(p)}  {p.relative_to(pkg).as_posix()}\n" for p in sorted(pkg.rglob("*")) if p.is_file()))
z=out/"ARRAY_V43_06A_AUTHOR_REVIEW.zip"
with zipfile.ZipFile(z,"w",zipfile.ZIP_DEFLATED) as zz:
    for p in sorted(pkg.rglob("*")):
        if p.is_file():zz.write(p,p.relative_to(pkg))
with zipfile.ZipFile(z) as zz:assert zz.testzip() is None;count=len(zz.namelist())
write(out/"V43_06A_BUILD_RESULT.json",json.dumps({**report,"zip_files":count,"zip_bytes":z.stat().st_size,"zip_sha256":sha(z)},indent=2)+"\n")
print("V43_06A_BUILD",json.dumps({"documents":stats,"zip_files":count,"zip_bytes":z.stat().st_size,"zip_sha256":sha(z)}))
