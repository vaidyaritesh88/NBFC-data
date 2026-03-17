import json

with open('nbfc_data.json') as f:
    raw_data = json.load(f)

peer_groups = {
    "All NBFCs": list(raw_data.keys()),
    "Corporate-backed / Diversified": ["BAF","CIFC","MMFS","LTFin","ABCLNBFC","TataCap","SUF","HDB","Poonawalla","PIEL","SBFC"],
    "Vehicle Financiers": ["CIFC","MMFS","SHTF","SCUF","SUF"],
    "Housing Finance (HFCs)": ["HDFC","LICHF","PNBHF","CANF","REPCO","GIC HF","IHFL","BajajHF","ABHFC","Dewan","GRUH","HUDCO"],
    "Affordable HFCs": ["Aavas","HomeFirst","Aptus","Aadhar","IndiaShelter"],
    "Gold Financiers": ["MGFL","MUTH"],
    "Microfinance / Small Ticket": ["CREDAG","Fusion","Spandana","Satin","Arman","MuthMicro","FiveStar","SBFC"],
    "Small Finance Banks": ["AU SFB","Equitas","Ujjivan","Jana SFB"],
    "Infrastructure / Power Finance": ["PFC","REC","HUDCO"],
    "Capital Markets / Diversified Fin": ["JM","Motilal","Edel","AB Capital"],
}

ratio_metrics = ['roa','roe','nim_aum','nim_ata','ci_ratio','gnpa','nnpa','npa_coverage','total_prov_coverage',
                 'crar','tier1','yield_on_aum','cost_of_funds','spread','tax_rate','ppop_gl',
                 'roa_rep','roe_rep','nim_aum_rep','ci_ratio_rep']

processed = {}
for key, nbfc in raw_data.items():
    p = dict(nbfc)
    for m in ratio_metrics:
        if m in p:
            p[m] = {fy: round(v*100, 2) for fy, v in p[m].items()}
    for m in ['nii_growth','ppop_growth','pat_growth','gl_growth','aum_growth','ta_growth','nw_growth']:
        if m in p:
            p[m] = {fy: round(v, 2) for fy, v in p[m].items()}
    for m in ['credit_cost','cost_avg_aum','credit_cost_rep','cost_avg_aum_rep']:
        if m in p:
            p[m] = {fy: round(v, 1) for fy, v in p[m].items()}
    for m in ['aum_abs','gross_loans_abs','total_assets_abs','networth_abs','borrowings_abs','disbursements_abs','total_equity_abs']:
        if m in p:
            p[m] = {fy: round(v, 2) for fy, v in p[m].items()}
    for m in ['pat','nii','ppop','opex','interest_earned','total_revenue','pat_reported','provisions']:
        if m in p:
            p[m] = {fy: round(v, 1) for fy, v in p[m].items()}
    processed[key] = p

# === DATA FIXES ===
# Fix 1: These NBFCs have BS data in Rs mn (mislabeled as Rs bn) - divide by 1000
bs_fix_nbfcs = ['Aadhar', 'BajajHF', 'Jana SFB', 'MuthMicro', 'Spandana']
bs_metrics_to_fix = ['aum_abs','gross_loans_abs','total_assets_abs','networth_abs',
                     'borrowings_abs','disbursements_abs','total_equity_abs']
for k in bs_fix_nbfcs:
    if k in processed:
        for m in bs_metrics_to_fix:
            if m in processed[k]:
                processed[k][m] = {fy: round(v / 1000, 2) for fy, v in processed[k][m].items()}

# Fix 2: Recalculate broken ratios for these NBFCs
for k in bs_fix_nbfcs:
    if k not in processed:
        continue
    p = processed[k]
    for fy in ['FY19','FY20','FY21','FY22','FY23','FY24','FY25']:
        pat = p.get('pat', {}).get(fy)
        ta = p.get('total_assets_abs', {}).get(fy)
        ta_prev = p.get('total_assets_abs', {}).get('FY' + str(int(fy[2:]) - 1)) if fy != 'FY19' else None
        te = p.get('total_equity_abs', {}).get(fy)
        te_prev = p.get('total_equity_abs', {}).get('FY' + str(int(fy[2:]) - 1)) if fy != 'FY19' else None
        # Recalculate RoA = PAT / Avg Total Assets (both in correct units now: pat in mn, ta in bn)
        if pat is not None and ta is not None:
            avg_ta = (ta + ta_prev) / 2 if ta_prev else ta
            roa_val = round((pat / (avg_ta * 1000)) * 100, 2) if avg_ta else None
            if roa_val is not None:
                p.setdefault('roa', {})[fy] = roa_val
        # Recalculate RoE = PAT / Avg Total Equity
        if pat is not None and te is not None:
            avg_te = (te + te_prev) / 2 if te_prev else te
            roe_val = round((pat / (avg_te * 1000)) * 100, 2) if avg_te else None
            if roe_val is not None:
                p.setdefault('roe', {})[fy] = roe_val

# Fix 3: AU SFB NNPA is in % not decimal - divide by 100 (it was already multiplied by 100 above)
if 'AU SFB' in processed and 'nnpa' in processed['AU SFB']:
    processed['AU SFB']['nnpa'] = {fy: round(v / 100, 2) for fy, v in processed['AU SFB']['nnpa'].items()}

data_json = json.dumps(processed)
groups_json = json.dumps(peer_groups)

with open('loan_book_data.json') as f:
    loan_book = json.load(f)
loan_book_json = json.dumps(loan_book)

with open('dashboard_template.html', 'r', encoding='utf-8') as f:
    template = f.read()

html = template.replace('__DATA_PLACEHOLDER__', data_json).replace('__GROUPS_PLACEHOLDER__', groups_json).replace('__LOANBOOK_PLACEHOLDER__', loan_book_json)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Dashboard written: dashboard.html ({len(html)} bytes)")
