"""Genera data.json para el visor a partir de la matriz de refuerzos y la base de procedimientos.

Uso:  python generar_datos.py Matriz_profilaxis_refuerzos.xlsx BD_ISO.xlsx
Requiere: pip install openpyxl
Deja data.json en la carpeta actual; cópielo junto a index.html y cambie VERSION en sw.js.
"""
import json, re, sys
import openpyxl

def clean(s): return re.sub(r"\s+", " ", str(s)).strip() if s is not None else ""

matriz_path, bd_path = sys.argv[1], sys.argv[2]
mx = openpyxl.load_workbook(matriz_path, data_only=True).active
bd = openpyxl.load_workbook(bd_path, data_only=True)

cols = {}
for c in range(3, mx.max_column + 1):
    h = clean(mx.cell(1, c).value)
    if not h: continue
    h = h.replace("Profilaxis:", "").strip()
    cols[c] = [d.strip().replace("Cefotaxime", "Cefotaxima") for d in re.split(r"\s+y\s+", h)]

matrix, ther = {}, []
for r in range(2, mx.max_row + 1):
    t1, t2 = clean(mx.cell(r, 1).value), clean(mx.cell(r, 2).value)
    if not t1 or len(t1) > 40 or t1.upper().startswith("NOTA"): continue  # fila vacía o nota general
    ther.append([t1, t2])
    key = "|".join(sorted(x for x in [t1, t2] if x))
    matrix[key] = {"+".join(sorted(cols[c])): (mx.cell(r, c).value or "").strip() for c in cols}

procs = [[clean(r[0]), clean(r[1]), clean(r[2]), clean(r[3])]
         for r in bd["Cirugía"].iter_rows(min_row=2, values_only=True) if r[0]]
specs = [clean(r[0]) for r in bd["Especialidades"].iter_rows(min_row=2, values_only=True) if r[0]]
recs = {clean(r[0]): str(r[1]).strip() for r in bd["Recomendaciones"].iter_rows(min_row=2, values_only=True) if r[0]}
adic = [[clean(r[0]).replace("del a piel", "de la piel"), clean(r[1])]
        for r in bd["Recomendaciones adicionales"].iter_rows(min_row=2, values_only=True) if r[0]]

def doses(sheet):
    out = {}
    for r in bd[sheet].iter_rows(min_row=2, values_only=True):
        if not r[0]: continue
        n = (clean(r[0]).replace("Ampicilina - Sulbactam", "Ampicilina/Sulbactam")
             .replace("Cefotaxime", "Cefotaxima").replace("Ciprofloxacina", "Ciprofloxacino"))
        iv = clean(r[2]); iv = iv + " horas" if iv.isdigit() else iv
        out[n] = [str(r[1]).strip(), iv]
    return out

data = dict(procs=procs, specs=specs, recs=recs, adic=adic, dA=doses("Dosis adultos"),
            dP=doses("Dosis pediatría"), matrix=matrix, ther=ther,
            regs=["+".join(sorted(v)) for v in cols.values()])
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)
print(f"data.json listo: {len(procs)} procedimientos, {len(ther)} filas de la matriz, {len(cols)} esquemas")
