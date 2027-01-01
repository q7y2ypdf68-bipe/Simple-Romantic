# uso: python3 ins_conselho.py <artN.py> <foto> <yoff>  (rodar da raiz do repo; serve p/ conselho e guia)
import sys, json, re, importlib.util
from PIL import Image
sys.path.insert(0,"social/visual-a/pacote-01-01-a-31-01/textos-artigos")
def load(p):
    s=importlib.util.spec_from_file_location("m",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.A
def obj(d, indent="  "):
    L=[indent+"{"]
    for k,v in d.items():
        if k=="sections":
            L.append(indent+"  sections: [")
            for sec in v: L.append(indent+"    "+json.dumps(sec,ensure_ascii=False)+",")
            L.append(indent+"  ],")
        else: L.append(indent+f"  {k}: {json.dumps(v,ensure_ascii=False)},")
    L.append(indent+"},"); return "\n".join(L)+"\n"
def ins(path,text):
    s=open(path,encoding="utf-8").read(); i=s.rstrip().rfind("];")
    open(path,"w",encoding="utf-8").write(s[:i]+text+s[i:])
ap,photo,yoff=sys.argv[1],sys.argv[2],int(sys.argv[3])
A=load(ap); im=Image.open(photo).convert("RGB"); w,h=im.size; ch=int(w*0.6)
im.crop((0,yoff,w,yoff+ch)).resize((1500,900),Image.LANCZOS).save(f"public/images/blog/{A['img']}.webp","WEBP",quality=82)
img=f"/images/blog/{A['img']}.webp"
cats=A.get("cat",["CONSELHO DA SEMANA","CONSEJO SEMANAL","TIP OF THE WEEK"])
series="CONSELHO DA SEMANA" if A["kind"]=="conselho" else None
conto=A["kind"]=="conto"
if conto: cats=["CONTOS","CUENTOS","STORIES"]
for lang,path,cat,date in (("pt","app/blog/posts.ts",cats[0],A["pt_date"]),("es","app/es/blog/parts/part-B.ts",cats[1],A["es_date"]),("en","app/en/blog/parts/part-F.ts",cats[2],A["en_date"])):
    t=A[lang]; d={"slug":A[lang+"_slug"],"title":t["title"]}
    if not conto: d["seoTitle"]=t["seo"]
    d["excerpt"]=t["excerpt"]; d["category"]=cat
    if series: d["series"]=series
    if conto:
        d["series"]="CONTOS"
        d["contentNotice"]={"label":"CONTO FICT\u00cdCIO","text":"Esta hist\u00f3ria \u00e9 uma obra de fic\u00e7\u00e3o. Personagens e acontecimentos foram criados para esta publica\u00e7\u00e3o."} if lang=="pt" else {"label":t["notice"][0],"text":t["notice"][1]}
    d.update(image=img,imageAlt=t["alt"],published=date,publishedIso=A["iso"],readTime=t["read"])
    if lang!="pt": d["translationOf"]=A["pt_slug"]
    d.update(intro=t["intro"],sections=t["sections"]); ins(path,obj(d))
tx=open("app/blog/translations.ts",encoding="utf-8").read()
row=f'  {{ pt: "{A["pt_slug"]}", es: "{A["es_slug"]}", en: "{A["en_slug"]}" }},\n'
i=tx.index("\n] as const;"); open("app/blog/translations.ts","w",encoding="utf-8").write(tx[:i+1]+row+tx[i+1:])
print("ok",A["pt_slug"])
