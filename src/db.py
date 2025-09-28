import json
import logging
import os

from hashlib import sha256

from pft_errors import DuplicateTransactionError


logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
log = logging.getLogger(__name__)


class Database:
    def __init__(self, db_file="database.json"):
        """
        Initialize the Database with the specified JSON file.
        """
        log.info("Initializing database...")

        self.db_file = db_file
        db_folder = os.path.dirname(__file__) + "/databases"
        os.makedirs(db_folder, exist_ok=True)
        self.db_file_path = os.path.join(db_folder, db_file)
        self.load()

    def load(self):
        """
        Load the database from the JSON file.
        """
        try:
            with open(self.db_file_path, 'r') as file:
                data = json.load(file)
                self.transaction_sequences = data.get("sequence")
                self.transaction = data.get("transaction")
        except FileNotFoundError:
            self.transaction_sequences = {
                "expenses_sequence": [],
                "income_sequence": []
            }
            self.transaction = {
                "expenses": dict(),
                "income": dict(),
            }
            self.save()
        except Exception as e:
            raise e

    def save(self):
        """
        Save the current state of the database to the JSON file.
        """
        try:
            with open(self.db_file_path, 'w') as file:
                json.dump(
                    dict(
                        sequence=self.transaction_sequences,
                        transaction=self.transaction),
                    file, indent=4)
        except Exception as e:
            log.error("Error saving database: %s", e)
            log.warning("Cleaning up database file: %s", self.db_file_path)
            if os.path.exists(self.db_file_path):
                os.remove(self.db_file_path)
            raise e

    def add_transaction(self, transaction, transaction_type):
        """
        Adds a transaction to the database.

        Args:
            transaction (dict): The transaction data to be added.
            transaction_type (str): The type of transaction, either
                "expenses" or "income".
        Raises:
            DuplicateTransactionError: If the transaction already exists.
        """
        log.info("adding transaction...")
        transaction_id = sha256(json.dumps(
           transaction).encode()).hexdigest()[:10]

        sequence, data = self.fetch_type_info(transaction_type)

        if transaction_id in data:
            raise DuplicateTransactionError

        sequence.append(transaction_id)
        data[transaction_id] = transaction
        self.save()

    def delete_transaction(self, transaction_id, transaction_type):
        """
        Deletes a transaction from the database.

        Args:
            transaction_id (str): The ID of the transaction to be deleted.
            transaction_type (str): The type of transaction, either
                "expenses" or "income".
        """
        log.info("deleting transaction...")
        sequence, data = self.fetch_type_info(transaction_type)

        if transaction_id in data:
            sequence.remove(transaction_id)
            del data[transaction_id]
            self.save()
        else:
            log.warning("Transaction ID %s not found in %s.",
                        transaction_id, transaction_type)

    def fetch_type_info(self, _type):
        """
        Fetches the sequence and data for a given transaction type.

        Args:
            _type (str): Transaction type, either "expenses" or "income".

        Returns:
            tuple: A tuple containing the sequence and data for the
            specified type.
        """
        type_map = dict(
            expenses=("expenses_sequence", "expenses"),
            income=("income_sequence", "income")
        )

        sequence, data = type_map.get(_type)
        return self.transaction_sequences.get(sequence), \
            self.transaction.get(data)
