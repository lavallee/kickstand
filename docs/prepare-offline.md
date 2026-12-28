# Prepare public data before you go offline

Small AI models that run on your own computer make many mistakes with raw government files. They do much better when the files have already been turned into clean tables. So do the hard part first, while you are online and nothing private is involved. Then disconnect and bring in your private records.

In our tests, a small model working offline answered 48 of 48 new questions correctly from tables made this way, against 37 of 48 from the raw files. That was one 35-billion-parameter model and eight well-known US datasets. A smaller model stayed unreliable even with clean tables.

## 1. Online: download and prepare

Put the publisher's own files in a folder, with their documentation: the data dictionary, the user guide and any release notes. Then give a strong AI assistant this instruction:

> Turn the public dataset in this folder into tables that are hard to misuse. A small AI model with no internet will use them to answer questions you can't predict. It reads files badly, confuses similar columns and trusts what it is told.
>
> - Keep the records, and every column someone might reasonably ask about. Don't reduce records to totals. List anything you leave out.
> - Use plain column names that say what is measured, the unit and who is counted. Turn codes into words and keep the original identifiers. Leave missing values empty, never a code such as 999.
> - Deal with known traps in the structure. One row for each thing. Repeated totals not repeated. Official measures already worked out, where the publisher defines a method. Categories that changed made comparable. Years that say what they mean.
> - Write READY.md, 60 lines at most: each table, what one row is, how to join, how to add up, and what the tables cannot answer.
> - Write COLUMNS.csv: table, column, meaning in one sentence, original file and column.
> - Save the script that builds the tables.
> - Check your totals against figures the publisher prints, and report both numbers. If there are none, say so.

Don't mention your private records or your story in this step. The choice of dataset can itself give something away, so for the most sensitive work prepare more than you need.

## 2. Still online: check it yourself

- Compare two or three totals with the publisher's own report.
- Open each table and look at ten rows.
- Read the part of READY.md that says what the tables cannot answer.

An AI made these tables and can be wrong. One mistake here will be in every answer.

## 3. Offline: work

Put the tables in a folder named after the dataset, and set `KICKSTAND_TABLES` to the folder above it. Kickstand's local server will then point your assistant to them. Without the server, tell the assistant to read READY.md first.

When you have an answer, ask the assistant to check its work again from the start. Then check it yourself against a published total before you rely on it.
