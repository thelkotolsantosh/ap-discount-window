"""Preview early-payment terms on a single-currency invoice batch."""
import argparse
import csv
import json
import re
from datetime import date
from pathlib import Path

FIELDS = "invoice,issued,deadline,due,gross_minor,rate_bps".split(",")


def parse_day(value):
    day = date.fromisoformat(value)
    if day.isoformat() != value:
        raise ValueError("use YYYY-MM-DD")
    return day


def preview(stream, payment):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError("expected " + ",".join(FIELDS))
    lines = {}
    total = saved = 0
    for number, row in enumerate(reader, 2):
        try:
            key, issued, deadline, due, gross, rate = map(str.strip, row)
            if not key or key in lines:
                raise ValueError("missing or repeated invoice ID")
            start, cutoff, end = map(parse_day, (issued, deadline, due))
            if not start <= cutoff <= end:
                raise ValueError("dates must follow issue, deadline, due order")
            if not all(re.fullmatch("[0-9]+", field) for field in (gross, rate)):
                raise ValueError("amount and rate require unsigned integers")
            amount, bps = int(gross), int(rate)
            if amount == 0 or bps > 10000:
                raise ValueError("positive amount and rate of 0 to 10000 required")
        except ValueError as error:
            raise ValueError(f"record {number}: {error}") from error

        if payment < start:
            lines[key] = {"status": "unissued"}
            continue
        if payment <= cutoff:
            status = "in_window"
        elif payment <= end:
            status = "expired"
        else:
            status = "overdue"
        discount = (amount * bps + 5000) // 10000 if payment <= cutoff else 0
        total += amount
        saved += discount
        lines[key] = {"status": status, "discount": discount, "net": amount - discount}
    if not lines:
        raise ValueError("no invoices")
    return {"payment_date": payment.isoformat(), "invoices": lines,
            "gross": total, "discount": saved, "net": total - saved}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path)
    parser.add_argument("--pay", required=True, type=parse_day)
    args = parser.parse_args()
    try:
        with args.batch.open(encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(preview(stream, args.pay), indent=2))
    except (ValueError, csv.Error, OSError) as error:
        parser.error(str(error))
