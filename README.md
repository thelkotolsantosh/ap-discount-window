# AP discount window

An accounts payable analyst can compare proposed settlement dates before a payment run. The offline Python CLI checks supplier deadlines, lists overdue items and estimates how much cash a full settlement would require.

## Quick start

Clone the repository and enter its root. Use Python 3.11+ with the standard library. The optional staging schema and its test require SQLite 3.37+.

    python discount.py examples/open.csv --pay 2026-12-13
    python -m unittest discover -s tests -v

The example uses paise. PAPER-15 earns a 2% discount on its last eligible day. Half a paise rounds up, giving 2,501 paise saved. FREIGHT-9 is past its discount window. TOOLS-2 is unissued and excluded. Net cash required is 197,524 paise (₹1,975.24). Try December 11 to see the freight discount too.

## Workflow and data

Export one currency of fully outstanding invoices as UTF-8 CSV using the exact examples/open.csv header. Use a unique invoice key across suppliers, ISO calendar dates, gross in positive minor units and basis points (100 equals 1%). Supply the actual settlement date to --pay.

In discount.py, preview validates each invoice and its single terms window before returning JSON. Both endpoints count. After the deadline the full amount applies, including on the due date. Later payments carry an overdue flag. Totals include every issued invoice. A malformed record stops the entire report. Tests in tests/ cover boundaries and totals.

## Operations

Run locally under a restricted account. An analyst prepares the report and a separate approver checks supplier terms in the ERP. This tool makes no payments. Archive the source export, command, commit and report together in access-controlled storage. Restore the export and rerun the same command to reproduce a review.

For optional SQLite staging, apply migrations/001_invoices.sql once to an empty database. Each row holds one invoice and its terms. Load a validated batch in a transaction and export columns in schema order with headers. The CLI reads CSV directly.

Partial payments, taxes, holidays and tiered discounts require external review. A future version could support multiple deadlines. See CONTRIBUTING.md for changes and LICENSE for MIT terms.
