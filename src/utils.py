import argparse

from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta


def validate_report_args(args):
    """
    Validate the arguments provided for generating a report.
    """
    if bool(args.start_date) != bool(args.end_date):
        raise argparse.ArgumentTypeError(
            "Both start-date and end-date must be provided or neither.")

    if args.month_and_year and (args.start_date or args.end_date):
        raise argparse.ArgumentTypeError(
            "You need to specify month-and-year OR start-date and end-date.")
    if args.month_and_year:
        month, year = args.month_and_year.split('/')
        if 1 <= int(month) <= 12:
            args.month = int(month)
        else:
            raise argparse.ArgumentTypeError("Month must be between 1 and 12.")

        if 1000 < int(year) <= datetime.now().year:
            args.year = int(year)
        else:
            raise argparse.ArgumentTypeError(
                "Year must be 4 digits and cannot be in the future.")

    if args.start_date and args.end_date:
        try:
            start_date = parse_date(args.start_date)
            end_date = parse_date(args.end_date)
            if start_date > end_date:
                raise argparse.ArgumentTypeError(
                    "Start date must be before end date.")
        except ValueError:
            raise argparse.ArgumentTypeError(
                "Dates must be in YYYY-MM-DD format.")


def get_report_range(args):
    """
    Get the start and end date for the report based on the provided arguments.
    """
    if args.month_and_year:
        start_date = datetime(year=args.year,
                              month=args.month,
                              day=1)
        end_date = start_date + relativedelta(months=1) - timedelta(days=1)
    else:
        start_date = args.start_date
        end_date = args.end_date

    if not start_date or not end_date:
        return start_date, end_date

    if start_date > datetime.now():
        raise argparse.ArgumentTypeError(
            "Start date cannot be in the future.")
    return get_strftime(start_date), get_strftime(end_date)


def validate_date(args):
    """
    Validate the arguments provided for adding a transaction.
    """
    if args.date:
        try:
            args.date = parse_date(args.date)
            if args.date > datetime.now().date():
                raise argparse.ArgumentTypeError(
                    "Date cannot be in the future.")
        except ValueError:
            raise argparse.ArgumentTypeError(
                "Date must be in YYYY-MM-DD format.")
    else:
        args.date = datetime.now()
    args.date = get_strftime(args.date)


def two_decimal_float(value):
    """
    Custom argparse type to ensure a float with two decimal places.
    """
    try:
        return round(float(value), 2)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{value} is not a valid float")


def parse_date(date_str):
    """
    Parse a date string in YYYY-MM-DD format and return a datetime.date object.
    """
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise argparse.ArgumentTypeError("Date must be in YYYY-MM-DD format.")


def get_strftime(date_obj):
    """
    Convert a datetime.date object to a string in YYYY-MM-DD format.
    """
    return date_obj.strftime("%Y-%m-%d")


def initialize_logger():
    """
    Initialize and return a logger instance.
    """
    import logging
    logging.basicConfig(level=logging.INFO,
                        format='%(asctime)s - %(levelname)s - %(message)s')
    return logging.getLogger(__name__)
