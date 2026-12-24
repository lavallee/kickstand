# National Bridge Inventory: culverts have their own rating and are easy to miss

- **Dataset:** National Bridge Inventory (NBI) (`fhwa-nbi`)
- **Publisher:** Federal Highway Administration (FHWA); this copy published by the Bureau of Transportation Statistics (BTS) (https://www.fhwa.dot.gov/bridge/nbi.cfm)
- **Domain:** infrastructure
- **Cited notes:** 8 (6 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/fhwa-nbi/

## Direct answer

Count rows where BRIDGE_CONDITION is P. Culverts are almost a quarter of the file and are rated only in the culvert column, so a rule built on the deck, superstructure and substructure ratings finds 38,188 poor bridges instead of 41,685. We used the 2025 copy published by the Bureau of Transportation Statistics, because the Federal Highway Administration's site did not open for our tool. Poor does not mean closed or unsafe to cross.

## Get the right file

From the data.gov entry open the BTS 'National Bridge Inventory' layer and download the CSV (about 282 MB, all states, one row per bridge). Do not take 'National Bridge Inventory Element Data', which is a different table about bridge parts. FHWA's own site also offers yearly text files per state; we could not open them.

- **What went wrong when we tried:** Every www.fhwa.dot.gov page we asked for returned HTTP 500 to a plain download tool, on two tries for the main download page. www.bts.gov and rosap.ntl.bts.gov returned 403. We did not try to get around this. The copy published by BTS, a sister agency of FHWA, downloaded in full from ArcGIS: ask https://hub.arcgis.com/api/download/v1/items/bd1b6ee967134ea68fac351cef461b5e/csv?layers=0 and it hands back a temporary link. A rebuilt export may have a different checksum for the same data.
- **Is it the latest?** The layer description states the inventory date ('as of June 20, 2025' when opened on 2026-12-24). Check FHWA's download page in a browser for a newer year; we could not see whether a 2026 inventory is out.
- **Tested edition:** 2025 inventory, as of June 20, 2025 (BTS National Transportation Atlas Database copy)
- **One row is:** One row per highway bridge or culvert longer than about 20 feet (624,193 rows in the file we opened)
- **Reading it:** UTF-8 with a byte-order mark, one header row. Read every code column as text: state, county, owner, structure number and ratings have leading zeros or the letter N. Condition ratings run 0 (failed) to 9, with N for not applicable. Lengths are in metres and DECK_AREA in square metres. DATE_OF_INSPECT_090 is month and year with the leading zero already lost (424 = April 2024). State plus structure number repeats in two pairs of rows.
- **File:** https://hub.arcgis.com/api/download/v1/items/bd1b6ee967134ea68fac351cef461b5e/csv?layers=0 (fetched 2026-12-24, sha256 5b8995a2a35e81b0eca98bd3d0296f2595b377338ffcc6df103993320d9f03ac)

## Check your total

- Bridges in the national inventory: 624,193 bridges from the file; 624,193 published at https://infobridge.fhwa.dot.gov/Data. Match.

## Questions it can answer

- How many bridges in my state or county are in poor condition? Filter STATE_CODE_001 and COUNTY_CODE_003, then count BRIDGE_CONDITION = 'P'.
- Who owns the poor bridges here? Same filter, grouped by OWNER_022: 01 state highway agency, 02 county, 03 town or township, 04 city.
- Which bridges are closed or have weight limits? OPEN_CLOSED_POSTED_041: K closed, P posted for load, R other restriction.
- How much traffic uses a bridge? ADT_029 with its count year YEAR_ADT_030. Daily vehicles, not people; do not add across bridges as if they were different drivers.

## What it cannot answer

- Is this bridge safe to cross, or about to collapse? 'Poor' is a condition class. 19,602 of the 41,685 poor bridges are open with no restriction. Use instead: The owner's latest inspection report
- How many footbridges, rail bridges or short culverts need repair? Every row in this file carries a highway and meets the 20-foot minimum. Use instead: The local public works, parks or railroad owner
- How many bridges got worse in the last year? One edition is one snapshot, and most bridges are not inspected every year. Use instead: Several yearly NBI editions matched on state and structure number, or FHWA's InfoBridge

## What we did not check

- FHWA's own text files were not opened, so nothing here is measured on them. The coding guide says NBI can hold extra records for roads passing under a bridge; this BTS copy has none.
- The poor-condition total was not checked against a publisher's printed table, because FHWA and BTS pages refused our tool. Our only independent check is the bridge count.
- InfoBridge shows the same number of bridges but does not say on that page which year it loaded.
- 18,048 bridges have packed coordinates more than 1 km from the file's decimal ones. We did not establish which is right.
- Bridges shared by two states can be listed by both; we did not remove or size these.
- BTS's layer details also point to a newer manual, the Specifications for the National Bridge Inventory (SNBI). We did not check whether later editions change columns or codes. The guide quoted here is a 1995 copy; any later corrections by FHWA were not seen.

## Worked scenario

- **Question:** How many bridges in my state are in poor condition?
- **Easy mistake:** Use only the three bridge ratings and you get 38,188 poor bridges; adding the culvert rating gives the correct 41,685.
- **What to do:** Use BRIDGE_CONDITION, or take the lowest of all four ratings while ignoring N.

## Top caveats

### Culverts have their own condition rating (`fhwa-nbi-01`)
- **What happens:** Use only the three bridge ratings and you get 38,188 poor bridges; adding the culvert rating gives the correct 41,685.
- **What to do:** Use BRIDGE_CONDITION, or take the lowest of all four ratings while ignoring N.
- **Source:** https://www.ecfr.gov/api/versioner/v1/full/2026-12-01/title-23.xml?part=490&section=490.409 (publisher, retrieved 2026-12-24)

### "Structurally deficient" changed meaning in 2018 (`fhwa-nbi-02`)
- **What happens:** Apply the pre-2018 rule and you get 46,433 deficient bridges; the current rule gives 41,685.
- **What to do:** For 2018 onward count a rating of 4 or less in items 58, 59, 60 or 62 only. Do not join 'poor' counts to older 'structurally deficient' counts as one series.
- **Source:** https://www.ecfr.gov/api/versioner/v1/full/2026-12-01/title-23.xml?part=490&section=490.411 (publisher, retrieved 2026-12-24)

### Federal measures weigh bridges by deck area (`fhwa-nbi-03`)
- **What happens:** Divide poor bridges by all bridges on the National Highway System and you get 2.94%; by deck area, as the federal measure does, it is 4.04%. For all bridges it is 6.68% by count and 4.86% by area.
- **What to do:** Say which one you use. To compare with a federal target or state performance report, use DECK_AREA and HIGHWAY_SYSTEM_104 = 1.
- **Source:** https://www.ecfr.gov/api/versioner/v1/full/2026-12-01/title-23.xml?part=490&section=490.409 (publisher, retrieved 2026-12-24)

### A bridge in a state is not always owned by the state (`fhwa-nbi-04`)
- **What happens:** Treat Iowa's poor bridges as the state agency's and you get 4,423; the state highway agency owns 26, and counties own 4,185.
- **What to do:** Filter on OWNER_022 before holding a state agency responsible.
- **Source:** https://www.in.gov/dot/div/contracts/standards/bridge_inspection/pubs/1995%20Recording%20and%20Coding%20Guide%20for%20the%20Structural%20Inventory%20and%20Appraisal%20of%20the%20Nations%20Bridges.pdf (publisher, retrieved 2026-12-24)

### Structure numbers repeat across states (`fhwa-nbi-05`)
- **What happens:** Count distinct structure numbers and you get 569,864 bridges; with the state code it is 624,191 (the file has 624,193 rows, including two repeated pairs).
- **What to do:** Join and deduplicate on STATE_CODE_001 plus STRUCTURE_NUMBER_008, both as text.
- **Source:** https://www.in.gov/dot/div/contracts/standards/bridge_inspection/pubs/1995%20Recording%20and%20Coding%20Guide%20for%20the%20Structural%20Inventory%20and%20Appraisal%20of%20the%20Nations%20Bridges.pdf (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Bridges in the national inventory is 624,193 bridges.
- Use BRIDGE_CONDITION, or take the lowest of all four ratings while ignoring N.
- For 2018 onward count a rating of 4 or less in items 58, 59, 60 or 62 only. Do not join 'poor' counts to older 'structurally deficient' counts as one series.
- Say which one you use. To compare with a federal target or state performance report, use DECK_AREA and HIGHWAY_SYSTEM_104 = 1.
- Filter on OWNER_022 before holding a state agency responsible.
- Join and deduplicate on STATE_CODE_001 plus STRUCTURE_NUMBER_008, both as text.

## FAQs

**Q: Is this bridge safe to cross, or about to collapse?**
A: 'Poor' is a condition class. 19,602 of the 41,685 poor bridges are open with no restriction. Use instead: The owner's latest inspection report

**Q: How many footbridges, rail bridges or short culverts need repair?**
A: Every row in this file carries a highway and meets the 20-foot minimum. Use instead: The local public works, parks or railroad owner

**Q: How many bridges got worse in the last year?**
A: One edition is one snapshot, and most bridges are not inspected every year. Use instead: Several yearly NBI editions matched on state and structure number, or FHWA's InfoBridge
