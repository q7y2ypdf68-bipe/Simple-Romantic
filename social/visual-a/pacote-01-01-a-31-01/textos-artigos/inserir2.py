import json, sys, importlib.util, re
from PIL import Image
def load(p):
    s=importlib.util.spec_from_file_location("m",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.A
def obj(d, indent="  "):
    lines=[indent+"{"]
    for k,v in d.items():
        if k=="sections":
            lines.append(indent+"  sections: [")
            for sec in v: lines.append(indent+"    "+json.dumps(sec,ensure_ascii=False)+",")
            lines.append(indent+"  ],")
        else: lines.append(indent+f"  {k}: {json.dumps(v,ensure_ascii=False)},")
    lines.append(indent+"},")
    return "\n".join(lines)+"\n"
def ins(path, text):
    s=open(path,encoding="utf-8").read()
    i=s.rstrip().rfind("];")
    s=s[:i]+text+s[i:]
    open(path,"w",encoding="utf-8").write(s)
def run(ap, photo, yoff):
    A=load(ap)
    im=Image.open(photo).convert("RGB"); w,h=im.size; ch=int(w*0.6)
    im.crop((0,yoff,w,yoff+ch)).resize((1500,900),Image.LANCZOS).save(f"public/images/blog/{A['img']}.webp","WEBP",quality=82)
    img=f"/images/blog/{A['img']}.webp"
    pt=A["pt"]; es=A["es"]; en=A["en"]
    notice_pt={"label":"CONTO FICTÍCIO","text":"Esta história é uma obra de ficção. Personagens e acontecimentos foram criados para esta publicação."}
    con=A.get("kind")=="conselho"
    if con:
        d=dict(slug=A["pt_slug"],title=pt["title"],seoTitle=pt["seo"],excerpt=pt["excerpt"],category="CONSELHO DA SEMANA",series="CONSELHO DA SEMANA",image=img,imageAlt=pt["alt"],published=A["pt_date"],publishedIso=A["iso"],readTime=pt["read"],intro=pt["intro"],sections=pt["sections"])
    else:
        d=dict(slug=A["pt_slug"],title=pt["title"],excerpt=pt["excerpt"],category="CONTOS",series="CONTOS",contentNotice=notice_pt,image=img,imageAlt=pt["alt"],published=A["pt_date"],publishedIso=A["iso"],readTime=pt["read"],intro=pt["intro"],sections=pt["sections"])
    ins("app/blog/posts.ts",obj(d))
    d=dict(slug=A["es_slug"],title=es["title"],excerpt=es["excerpt"],category="CUENTOS",series="CONTOS",contentNotice={"label":es["notice"][0],"text":es["notice"][1]},image=img,imageAlt=es["alt"],published=A["es_date"],publishedIso=A["iso"],readTime=es["read"],translationOf=A["pt_slug"],intro=es["intro"],sections=es["sections"])
    ins("app/es/blog/parts/part-B.ts",obj(d))
    d=dict(slug=A["en_slug"],title=en["title"],excerpt=en["excerpt"],category="STORIES",series="CONTOS",contentNotice={"label":en["notice"][0],"text":en["notice"][1]},image=img,imageAlt=en["alt"],published=A["en_date"],publishedIso=A["iso"],readTime=en["read"],translationOf=A["pt_slug"],intro=en["intro"],sections=en["sections"])
    ins("app/en/blog/parts/part-F.ts",obj(d))
    t=open("app/blog/translations.ts",encoding="utf-8").read()
    row=f'  {{ pt: "{A["pt_slug"]}", es: "{A["es_slug"]}", en: "{A["en_slug"]}" }},\n'
    m=re.search(r'\n\];',t); t=t[:m.start()+1]+row+t[m.start()+1:]
    open("app/blog/translations.ts","w",encoding="utf-8").write(t)
run("/home/claude/jan-artigos/art1.py","social/fotos-dez/casal-conto-03-01.jpg",120)
run("/home/claude/jan-artigos/art2.py","social/fotos-dez/casal-conto-10-01.jpg",20)
