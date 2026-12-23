"""Offline extraction of England and Wales UK HPI sales volumes.
Primary source, OGL v3.0 terms and retrieval details: archive/PROVENANCE.md.
"""
from pathlib import Path
import csv
import hashlib
from datetime import date

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'archive/source.csv'
SHA256 = 'c9b8d3e19099e08e6f431f5d9b527d0ae13ca3632345e1c173ebe29b5f1ac9ad'

def build():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SHA256, 'Frozen source changed; review before replacing snapshot'
    with SOURCE.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == ['Date', 'Region_Name', 'Area_Code', 'Sales_Volume']
        source = list(reader)
    assert len(source) == 148668, 'Unexpected source row count'
    rows = []
    for r in source:
        if r['Area_Code'] != 'K04000001':
            continue
        assert r['Region_Name'] == 'England and Wales'
        d = date.fromisoformat(r['Date'])
        assert d.day == 1 and r['Sales_Volume'].isdigit()
        rows.append((d.isoformat(), int(r['Sales_Volume'])))
    rows.sort()
    assert len(rows) == 380 and rows[0] == ('1995-01-01', 49630) and rows[-1] == ('2026-08-01', 47161)
    months = [int(d[:4])*12 + int(d[5:7]) for d,_ in rows]
    assert all(b-a == 1 for a,b in zip(months,months[1:])), 'Missing/duplicate month'
    assert dict(rows)['2020-04-01'] == 25054 and dict(rows)['2021-06-01'] == 169769
    # Cross-check the selected aggregate against the two non-overlapping nations.
    nations = {(r['Date'],r['Area_Code']):int(r['Sales_Volume']) for r in source if r['Area_Code'] in ['E92000001','W92000004']}
    differences = {d: count - nations[(d,'E92000001')] - nations[(d,'W92000004')] for d,count in rows if count != nations[(d,'E92000001')] + nations[(d,'W92000004')]}
    assert differences == {'2025-01-01': 6}, ('Unexpected source aggregation discrepancy', differences)
    (ROOT/'data').mkdir(exist_ok=True)
    with (ROOT/'data/monthly.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f,lineterminator='\n');writer.writerow(['date','registered_sales']);writer.writerows(rows)
    print(f'Wrote {len(rows)} months; 379 aggregates equal England plus Wales; one documented source discrepancy')

if __name__ == '__main__':
    build()
