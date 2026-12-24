# Why do Small Business Administration loans show $0 in USAspending obligations?

This page covers one agency, the Small Business Administration, for fiscal year 2025, not the whole government. Use its Full assistance file from the Award Data Archive, plus the separate contracts file. The obligation column adds up to $0 for its 7(a) loans, while the loans approved had a face value of $37.3 billion. Sum face_value_of_loan on new-award rows (action_type_code A1), and call the result loans approved, not government spending.

## Checklist

- Compare your total with the published one: SBA 7(a) loans approved, fiscal year 2025 is 78,078 loans.
- Compare your total with the published one: SBA 7(a) dollars approved, fiscal year 2025 is 37,287,816,200 dollars.
- For loan programs, report face value as lending and subsidy cost as cost, each under its own name. Never add face value to grant or contract dollars.
- To match SBA's approval figures, keep only rows with action_type_code A1. Use all rows only when you want the net change during the year.
- Say approved, not made or received. Even the amount left after later changes is not money paid out. Changes made after September 30 are in the next year's file.
- For one year's commitments, sum federal_action_obligation. Use a total_ column only after reducing the file to one row per award.
- Keep the negatives in an official total, but separate the programs being closed out before describing what the agency awarded this year.

Full dataset guide: https://kickstand.fyi/datasets/usaspending-awards/
