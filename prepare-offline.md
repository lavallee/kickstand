# Prepare public data before you go offline

Small AI models that run on your own computer make many mistakes with raw government files. They do much better when awkward files have already been turned into clean tables. So do that part first, while you are online and nothing private is involved. Then disconnect and bring in your private records.

In our tests, a small model working offline answered 48 of 48 new questions correctly from tables made this way, against 37 of 48 from the raw files. That was one 35-billion-parameter model and eight well-known US datasets. A smaller model stayed unreliable even with clean tables.

**Check first whether you need to.** Preparing helps when files are awkward: codes instead of words, several rows for one thing, a figure that has to be worked out. When we tested one reporting job with IRS files that already had one row per organization, the small model got 21 of 24 answers right from the files as they came. From sixteen prepared versions it got 150 of 192. If a file opens as a plain table you can read, take it and its documentation offline and skip the conversion.

## 1. Online: download and prepare

Give a strong AI assistant this instruction, with the job in general terms ("check a list of organizations against the government's records", not whose list or why):

> Prepare official public data for a small AI model that will work with no internet. It reads files badly, confuses similar columns and trusts what it is told. Work in this order, and have something usable after each step.
>
> 1. **Download only what the job needs**, from the publisher, with the data dictionary. Name anything else that might help, but don't fetch it.
> 2. **Look before you convert.** If a file already has one row for each thing and readable columns, keep it as it is and explain it. Rebuild a file only to fix something: repeated totals, codes that need words, several rows for one thing, missing-value codes such as 999, lost leading zeros, or an official measure that has to be worked out.
> 3. **Write READY.md now**, 60 lines at most: each table, what one row is, how to join, how to add up, and what the data cannot answer. Keep it up to date as you go.
> 4. **Convert what needs it.** Keep the records and the original identifiers; don't reduce them to totals. Use plain column names that say what is measured, the unit and who is counted. Leave missing values empty. Save the script. Use pandas or DuckDB and ordinary gzip: row-by-row Python and heavy compression such as xz can take many minutes on a large file.
> 5. **Never write over a good table.** Write to a temporary name and rename it when it is finished.
> 6. **Check and stop.** Open every finished file and read it to the end. Compare row counts or totals with figures the publisher prints, and report both; if there are none, say so. Delete unfinished files. Don't build extra tools or tables the job doesn't need. Aim for 15 minutes.

Don't mention your private records or your story in this step. The choice of dataset can itself give something away, so for the most sensitive work prepare more than you need.

## 2. Still online: check it yourself

- Compare two or three totals with the publisher's own report.
- Open each table and look at ten rows.
- Read the part of READY.md that says what the data cannot answer.

An AI prepared this and can be wrong. One mistake here will be in every answer.

## 3. Offline: work

Put the tables in a folder named after the dataset, and set `KICKSTAND_TABLES` to the folder above it. Kickstand's local server will then point your assistant to them. Without the server, tell the assistant to read READY.md first.

When you have an answer, ask the assistant to check its work again from the start, and to save the script that produced it. Then:

    python3 mcp/record.py final.py --question "What you asked" --answer 12 --out record.md

This runs the script again and writes down what it used and what it printed, and flags a file that is cut short. It shows how the answer was made, not that it is right. Check the answer against a published total, or look up a few results by hand, before you rely on it.
