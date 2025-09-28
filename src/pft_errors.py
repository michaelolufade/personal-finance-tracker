class DuplicateTransactionError(Exception):
    """Exception raised for duplicate transactions."""
    def __init__(self, message="Transaction already exists."):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"DuplicateTransactionError: {self.message}"
