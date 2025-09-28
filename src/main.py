#!/usr/bin/env python3
import argparse

from constant import TransactionType, Command
from pft import PersonalFinanceTracker
from utils import (get_report_range,
                   two_decimal_float,
                   validate_date,
                   validate_report_args,)


parser = argparse.ArgumentParser(description="Personal Finance Tracker CLI")
subparsers = parser.add_subparsers(dest="command")

add_item_parser = subparsers.add_parser(Command.ADD,
                                        help="Add a new transaction")
add_item_parser.add_argument("--merchant", "-m", type=str.capitalize,
                             required=True,
                             help="Name of entity whom transaction was made")
add_item_parser.add_argument("--amount", "-a", type=two_decimal_float,
                             required=True,
                             help="Amount of transaction in currency unit")
add_item_parser.add_argument("--type", "-t", type=str.lower, required=True,
                             choices=TransactionType.ALL,
                             help=("Type of transaction, either 'expenses' "
                                   "or 'income'"))
add_item_parser.add_argument("--date", "-d",
                             help=("Date of the transaction in YYYY-MM-DD "
                                   "format (default: today's date)"))

del_parser = subparsers.add_parser(Command.DELETE,
                                   help="Delete a transaction")
del_parser.add_argument("--id", "-i", type=str, required=True,
                        help="ID of the transaction to be deleted")
del_parser.add_argument("--type", "-t", type=str.lower, required=True,
                        choices=TransactionType.ALL,
                        help=("Type of transaction, either 'expenses' "
                              "or 'income'"))

report_parser = subparsers.add_parser(Command.GENERATE_REPORT,
                                      help="Generate a financial report")
report_parser.add_argument("--start-date", "-s",
                           help="Start date for the report in YYYY-MM-DD \
                               format")
report_parser.add_argument("--end-date", "-e",
                           help="End date for the report in YYYY-MM-DD format")
report_parser.add_argument("--month-and-year", "-M",
                           help="Generate report for a specific month of the \
                               year in the format MM/YYYY")

if __name__ == "__main__":
    args = parser.parse_args()
    if args.command == Command.GENERATE_REPORT:
        validate_report_args(args)
        args.start_date, args.end_date = get_report_range(args)
    elif args.command == Command.ADD:
        validate_date(args)

    app = PersonalFinanceTracker(args)
    app.run()
