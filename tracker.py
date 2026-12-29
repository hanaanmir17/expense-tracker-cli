"""A simple command-line expense tracker backed by a CSV file."""
import csv
import math
import sys
from datetime import date
from pathlib import Path
CSV_FILE = Path("expenses.csv")
FIELDS = ["date", "category", "amount", "note"]
def ensure_file():
  if not CSV_FILE.exists():
    with CSV_FILE.open("w", newline="") as f:
      csv.writer(f).writerow(FIELDS)
def is_valid_amount(amount):
  try:
    return math.isfinite(float(amount))
  except ValueError:
    return False
def add(category, amount, note=""):
  if not is_valid_amount(amount):
    print(f"Invalid amount: '{amount}' (expected a number such as 12.50)")
    return
  ensure_file()
  with CSV_FILE.open("a", newline="") as f:
    csv.writer(f).writerow([date.today().isoformat(), category, amount, note])
  print(f"Added expense: {category} - {amount}")
def read_expenses():
  ensure_file()
  with CSV_FILE.open(newline="") as f:
    return list(csv.DictReader(f))
def list_expenses():
  expenses = read_expenses()
  if not expenses:
    print("No expenses recorded yet.")
    return
  for e in expenses:
    print(f"{e['date']} | {e['category']:<15} | {e['amount']:>8} | {e['note']}")
def summary():
  totals = {}
  for e in read_expenses():
    totals[e["category"]] = totals.get(e["category"], 0) + float(e["amount"])
  if not totals:
    print("No expenses recorded yet.")
    return
  for category, total in sorted(totals.items(), key=lambda x: -x[1]):
    print(f"{category:<15} {total:.2f}")
  print(f"{'TOTAL':<15} {sum(totals.values()):.2f}")
def main():
  if len(sys.argv) < 2:
    print("Usage: python tracker.py [add CATEGORY AMOUNT [note] | list | summary]")
    return
  command = sys.argv[1]
  if command == "add" and len(sys.argv) > 3:
    note = " ".join(sys.argv[4:]) if len(sys.argv) > 4 else ""
    add(sys.argv[2], sys.argv[3], note)
  elif command == "list":
    list_expenses()
  elif command == "summary":
    summary()
  else:
    print("Usage: python tracker.py [add CATEGORY AMOUNT [note] | list | summary]")
if __name__ == "__main__":
  main()
