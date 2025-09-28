from constant import Command
from db import Database
from prettytable import PrettyTable
from utils import initialize_logger


log = initialize_logger()


class PersonalFinanceTracker:
    """
    Main application class for the Personal Finance Tracker.
    """
    def __init__(self, args):
        self.db = Database()
        self.args = args

    def run(self):
        """
        Run the application based on the provided command-line arguments.
        """
        if self.args.command == Command.GENERATE_REPORT:
            self.generate_report()

        elif self.args.command == Command.ADD:
            transaction = dict(
                merchant=self.args.merchant,
                amount=self.args.amount,
                date=self.args.date,
            )
            self.db.add_transaction(
                transaction,
                self.args.type
            )
        elif self.args.command == Command.DELETE:
            self.db.delete_transaction(
                self.args.id,
                self.args.type
            )

    def generate_report(self):
        """
        Generate a financial report based on the provided date range."""
        log.info("Generating report...")
        log.info(f"Report from {self.args.start_date} to {self.args.end_date}")

        self.db.load()
        expenses = self.db.transaction.get("expenses", {})
        income = self.db.transaction.get("income", {})

        income_table = PrettyTable()
        expenses_table = PrettyTable()

        income_table.field_names = ["ID", "Merchant", "Amount", "Date"]
        expenses_table.field_names = ["ID", "Merchant", "Amount", "Date"]

        for txn_id, txn in expenses.items():
            expenses_table.add_row([txn_id, txn['merchant'],
                                   txn['amount'], txn['date']])

        for txn_id, txn in income.items():
            income_table.add_row([txn_id, txn['merchant'],
                                 txn['amount'], txn['date']])

        log.info(f"Income:\n{income_table}")
        log.info(f"\nExpenses:\n{expenses_table}")
