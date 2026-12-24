#!/usr/bin/env python3
"""Measure traps in the IRS EO BMF region files. Usage: probe.py <raw dir>"""
import json, sys
import duckdb

raw = sys.argv[1]
c = duckdb.connect()
c.execute("set memory_limit='2GB'; set threads=2")
c.execute(f"""create temp table b as select EIN ein, NAME name, STATE state, "GROUP" grp, SUBSECTION sub, AFFILIATION aff,
  FOUNDATION fnd, TAX_PERIOD tp, FILING_REQ_CD fr, PF_FILING_REQ_CD pf, NTEE_CD ntee,
  REVENUE_AMT::hugeint rev, INCOME_AMT::hugeint inc, ASSET_AMT::hugeint ast
  from read_csv('{raw}/eo[1-4].csv', all_varchar=true, header=true)""")
C3 = "sub='03'"
Q = {
    "rows": "count(*)",
    "distinct_eins": "count(distinct ein)",
    "c3_rows": f"count(*) filter ({C3})",
    "c4_rows": "count(*) filter (sub='04')",
    # EIN read as a number loses its leading zeros
    "eins_leading_zero": "count(*) filter (ein like '0%')",
    "eins_matching_after_numeric_import": "count(*) filter (cast(cast(ein as bigint) as varchar)=ein)",
    # group rulings
    "c3_subordinates": f"count(*) filter ({C3} and aff='9')",
    "c3_not_subordinates": f"count(*) filter ({C3} and aff<>'9')",
    # revenue: zero, blank, real
    "c3_revenue_zero": f"count(*) filter ({C3} and rev=0)",
    "c3_revenue_zero_990n": f"count(*) filter ({C3} and rev=0 and fr='02')",
    "c3_revenue_zero_full_filers": f"count(*) filter ({C3} and rev=0 and fr='01')",
    "c3_revenue_blank": f"count(*) filter ({C3} and rev is null)",
    "c3_revenue_blank_no_tax_period": f"count(*) filter ({C3} and rev is null and tp is null)",
    "c3_median_revenue_all_nonblank": f"median(rev) filter ({C3})",
    "c3_median_revenue_full_filers": f"median(rev) filter ({C3} and fr='01')",
    # private foundations
    "pf_rows": "count(*) filter (sub='03' and pf='1')",
    "pf_with_revenue": "count(*) filter (sub='03' and pf='1' and rev is not null)",
    "pf_with_assets": "count(*) filter (sub='03' and pf='1' and ast is not null)",
    "gates_foundation_trust_income": "max(inc) filter (ein='911663695')",
    "gates_foundation_trust_assets": "max(ast) filter (ein='911663695')",
    # mixed years
    "c3_revenue_all_periods": f"sum(rev) filter ({C3})",
    "c3_revenue_2025_periods": f"sum(rev) filter ({C3} and tp like '2025%')",
    "c3_with_period_before_2024": f"count(*) filter ({C3} and tp < '202401')",
    # churches
    "c3_ntee_x": f"count(*) filter ({C3} and ntee like 'X%')",
    "c3_foundation_code_church": f"count(*) filter ({C3} and fnd='10')",
    "c3_church_ntee_x": f"count(*) filter ({C3} and fnd='10' and ntee like 'X%')",
    "c3_church_no_ntee": f"count(*) filter ({C3} and fnd='10' and ntee is null)",
    "ntee_blank": "count(*) filter (ntee is null)",
    # address
    "kaiser_georgia_filed_from_ca": "count(*) filter (name='KAISER FOUNDATION HEALTH PLAN OF GEORGIA INC' and state='CA')",
}
row = c.execute("select " + ", ".join(Q.values()) + " from b").fetchone()
print(json.dumps({k: (int(v) if float(v) == int(v) else float(v)) for k, v in zip(Q, row)}, indent=1))
