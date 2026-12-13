# FAQ

## 1. What does this utility preview?

It estimates discounts and net cash for settling open supplier invoices on one date.

## 2. Which error does it help prevent?

It flags expired discounts that could lead to short payments.

## 3. Who reviews the results?

AP analysts prepare scenarios for a payment approver.

## 4. What does each line show?

Issued invoices show status, savings and net amount. Future invoices show unissued.

## 5. Which language implements the rules?

Python uses integer multiplication and division for exact monetary rounding.

## 6. What handles the input?

The standard csv reader processes quoted fields and the datetime module validates dates.

## 7. Which versions are required?

Use Python 3.11+ and SQLite 3.37+ for the schema test.

## 8. How do I install it?

Download the source and enter its root. All runtime imports ship with Python.

## 9. How do I configure supplier terms?

Enter each invoice’s absolute deadline and rate_bps in the export.

## 10. How do I run the demonstration?

Run python discount.py examples/open.csv --pay 2026-12-13 from the root.

## 11. Where are the components?

discount.py processes the sample in examples while tests and migrations contain checks and optional SQL.

## 12. How are fractions rounded?

Each invoice rounds half up to the nearest minor unit before summation.

## 13. Can invoice numbers repeat across vendors?

Prefix each number with its supplier ID to form a unique key.

## 14. How do I save a scenario?

Redirect standard output to a protected JSON file named for the proposed date.

## 15. How do I compare settlement dates?

Run the same export twice with different --pay values and compare invoice statuses and net totals.

## 16. What happens if one record fails?

The command exits with an error before printing any report.

## 17. Why is a discount zero inside the window?

A zero rate or a saving below half a minor unit rounds to zero.

## 18. Why does the gross total differ from my file?

Check for unissued rows whose issue date falls after the proposed payment.

## 19. How do I test the calculation?

Run python -m unittest discover -s tests -v to exercise rounding and eligibility.

## 20. How should I report a discrepancy?

Provide a fictional CSV row, payment date and hand calculation following CONTRIBUTING.md.

## 21. Can I mix currencies?

Use a separate file for each currency because totals assume a common unit.

## 22. Does this authorize payments?

An approver must review the preview and use the organization’s payment system.

## 23. What would improve complex terms?

Multiple discount tiers could model a decreasing rate as the due date approaches.

## 24. How should I protect invoice details?

Keep exports and reports outside version control and restrict read access to finance staff.

## 25. Where can I check the staging layout?

See migrations/001_invoices.sql and the operations section in README.md.
