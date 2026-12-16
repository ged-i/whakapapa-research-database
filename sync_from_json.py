"""
sync_from_json.py — rebuild the research sheets in the workbook from docs/data/*.json.

The map commits tupuna.json, claims.json, discrepancies.json and documents.json to the repo directly, so for
those tables the JSON is the master record and the workbook is a report. Run this after pulling:

    python sync_from_json.py [TKM_Iwi_Hapu_Marae_Database.xlsx]
"""
import json, sys, pathlib
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
xlsx = sys.argv[1] if len(sys.argv) > 1 else "TKM_Iwi_Hapu_Marae_Database.xlsx"
wb = load_workbook(xlsx); D = pathlib.Path("docs/data")
HDR_FILL=PatternFill("solid",fgColor="1F3864"); HDR_FONT=Font(name="Arial",bold=True,color="FFFFFF",size=10); BODY=Font(name="Arial",size=10)
def write(title, cols, rows, widths=None):
    if title in wb.sheetnames: del wb[title]
    ws = wb.create_sheet(title); ws.append(cols)
    for c in range(1,len(cols)+1):
        cell=ws.cell(row=1,column=c); cell.fill=HDR_FILL; cell.font=HDR_FONT; cell.alignment=Alignment(vertical="center",wrap_text=True)
        ws.column_dimensions[get_column_letter(c)].width=(widths or [18]*len(cols))[c-1]
    for r in rows:
        ws.append([("" if v is None else (json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v)) for v in r])
    for row in ws.iter_rows(min_row=2):
        for cell in row: cell.font=BODY; cell.alignment=Alignment(vertical="top",wrap_text=True)
    ws.freeze_panes="A2"
    if rows:
        t=Table(displayName=title,ref=f"A1:{get_column_letter(len(cols))}{len(rows)+1}"); t.tableStyleInfo=TableStyleInfo(name="TableStyleLight1",showRowStripes=True); ws.add_table(t)
    print(f"{title}: {len(rows)} rows")
tup = json.loads((D/"tupuna.json").read_text(encoding="utf-8"))
docs = json.loads((D/"documents.json").read_text(encoding="utf-8")) if (D/"documents.json").exists() else []
tc=["tupuna_id","name","other_names","born","died","birthplace","mother","father","notes","source"]
rn_txt=lambda t:" | ".join(f"{r['field']}: {r['proposed']} [{r['status']}]" for r in t.get("research_notes",[]))
write("Tupuna", tc+["research_notes"], [[t.get(c,"") for c in tc]+[rn_txt(t)] for t in tup], [10,28,24,12,12,26,24,24,50,30,50])
rc=["note_id","tupuna_id","name","kind","field","current","proposed","evidence","documents","status","date"]
write("Tupuna_Research_Note", rc, [[t["tupuna_id"] if c=="tupuna_id" else t["name"] if c=="name" else r.get(c,"") for c in rc] for t in tup for r in t.get("research_notes",[])], [9,10,26,16,18,30,50,40,20,18,11])
# Hannah's direct lines (same rules as the map: parents via Mother/Father/Child links)
cfg_p=D/"direct_line.json"
if cfg_p.exists():
    cfg=json.loads(cfg_p.read_text(encoding="utf-8")); by={t["tupuna_id"]:t for t in tup}; par={i:set() for i in by}
    for t in tup:
        for l in t.get("links",[]):
            if l.get("location_type")!="Tupuna" or l.get("location_ref") not in by: continue
            a,o,r=t["tupuna_id"],l["location_ref"],l.get("relationship")
            if r in ("Mother","Father"): par[a].add(o)
            elif r=="Child": par[o].add(a)
    roots={l["root"]:l["label"] for l in cfg["lines"]}; M={cfg["subject"]:(0,set(roots.values()))}
    def walk(i,g,line):
        for p_ in par[i]:
            ln=line or roots.get(p_); g0,ls=M.get(p_,(g,set())); ls|=({ln} if ln else set(roots.values())); M[p_]=(min(g0,g),ls); walk(p_,g+1,ln)
    walk(cfg["subject"],1,None)
    GN=["subject","parent","grandparent","great-grandparent"]+[f"{k}x great-grandparent" for k in range(2,9)]
    nrec=lambda i:sum(1 for d in docs if any(n.get("tupuna_id")==i for n in d.get("names",[])))
    write("Direct_Line", ["tupuna_id","name","other_names","generation","relationship_to_subject","line","born","died","parents","court_records","research_notes"],
        [[i,by[i]["name"],by[i].get("other_names",""),g,GN[g] if g<len(GN) else f"gen {g}","; ".join(sorted(ls)),by[i].get("born",""),by[i].get("died",""),"; ".join(by[x]["name"] for x in par[i]),nrec(i),rn_txt(by[i])] for i,(g,ls) in sorted(M.items(),key=lambda kv:kv[1][0])],
        [9,28,22,8,20,30,10,12,40,8,50])
    lab={l["key"]:l["label"] for l in cfg["lines"]}
    write("Direct_Line_Land", ["block","line","status","current_holder","how_it_came_down","documents"],
        [[x["block"],lab.get(x["line"],""),cfg["statuses"][x["status"]],x["holder"],x["path"],x["docs"]] for x in cfg["land"]]+[[cfg["disclaimer"],"","","","",""]], [30,28,28,30,70,24])
lc=["link_id","tupuna_id","location_type","location_ref","location_detail","latitude","longitude","relationship","notes","source","as_recorded","linz_title","shares","source_id"]
write("Tupuna_Location", lc, [[l.get(c,"") if c!="tupuna_id" else t["tupuna_id"] for c in lc] for t in tup for l in t.get("links",[])], [9,10,14,30,30,11,11,16,40,28,24,12,10,9])
ic=["identity_id","tupuna_id","name","source_id","date","document_url","note"]
write("Tupuna_Identity", ic, [[x.get(c,"") if c!="tupuna_id" else t["tupuna_id"] for c in ic] for t in tup for x in t.get("identities",[])], [10,10,30,10,12,44,40])
ec=["event_id","tupuna_id","type","date","place_type","place_ref","place_detail","latitude","longitude","description","source_id","confidence","document_url","note"]
write("Tupuna_Event", ec, [[x.get(c,"") if c!="tupuna_id" else t["tupuna_id"] for c in ec] for t in tup for x in t.get("events",[])], [9,10,18,12,10,26,30,11,11,44,10,11,40,30])
dc=["disc_id","tupuna_id","title","side_a","side_b","hypothesis","status","opened","note"]
disc = json.loads((D/"discrepancies.json").read_text(encoding="utf-8")) if (D/"discrepancies.json").exists() else []
write("Discrepancy", dc, [[x.get(c,"") for c in dc] for x in disc], [9,10,40,36,36,36,10,12,30])
cc=["claim_id","source_id","subject_type","subject_ref","subject_detail","relationship","object_ref","object_detail","page_url","retrieved","confidence","note"]
clm = json.loads((D/"claims.json").read_text(encoding="utf-8"))
write("Claim", cc, [[x.get(c,"") for c in cc] for x in clm], [9,9,11,24,28,16,24,24,44,12,11,40])
docs = json.loads((D/"documents.json").read_text(encoding="utf-8")) if (D/"documents.json").exists() else []
doc_c=["document_id","doc_no","type","type_label","folder","title","blocks_recorded","block_ids","record_date","effective_date","court","judge","minute_book","pages","page_range","file_name","drive_id","url","source_id","status","summary","notes"]
write("Document", doc_c, [[("; ".join(map(str,x.get(c) or [])) if c in ("blocks_recorded","block_ids") else x.get(c,"")) for c in doc_c] for x in docs], [12,10,6,14,12,44,24,16,12,12,28,20,14,7,10,40,30,44,9,14,50,40])
dn_c=["document_id","name","role","sex","age","shares","tupuna_id","confidence","note"]
write("Document_Name", dn_c, [[x["document_id"] if c=="document_id" else n.get(c,"") for c in dn_c] for x in docs for n in x.get("names",[])], [12,30,14,6,6,12,10,11,40])
wb.save(xlsx); print("saved", xlsx)
