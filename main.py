from datetime import datetime
from storage import initialize_storage
from receipt_manager import (
    add_receipt,
    get_all_receipts,
    search_receipts,
    filter_receipts_by_month,
    delete_receipt,
    validate_purchase_date,
    get_today
)
from reports import (
    calculate_total,
    monthly_report,
    yearly_report
)


def get_amount():
    try:
        amount = float(input("Enter amount: ₹"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return None

        return round(amount, 2)

    except ValueError:
        print("Please enter a valid amount.")
        return None


def display_receipts(receipts):
    if not receipts:
        print("\nNo receipts found.")
        return

    print("\n" + "=" * 55)
    print("                 RECEIPT RECORDS")
    print("=" * 55)

    for receipt in receipts:
        print(f"\nReceipt ID : {receipt['id']}")
        print(f"Shop       : {receipt['shop_name']}")
        print(f"Category   : {receipt['category']}")
        print(f"Amount     : ₹{receipt['amount']:.2f}")
        print(f"Date       : {receipt['purchase_date']}")
        print(f"Description: {receipt['description']}")
        print("-" * 55)

    print(f"Total Receipts: {len(receipts)}")
    print(f"Total Amount  : ₹{calculate_total(receipts):.2f}")


def add_new_receipt():
    print("\n--- ADD NEW RECEIPT ---")

    shop_name = input("Enter shop name: ").strip()
    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if not shop_name or not category or not description:
        print("All text fields are required.")
        return

    amount = get_amount()
    if amount is None:
        return

    purchase_date = input(
        f"Enter purchase date (YYYY-MM-DD) "
        f"[Press Enter for {get_today()}]: "
    ).strip()

    if not purchase_date:
        purchase_date = get_today()

    if not validate_purchase_date(purchase_date):
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    receipt = add_receipt(
        shop_name,
        category,
        amount,
        purchase_date,
        description
    )

    print("\nReceipt saved successfully!")
    print(f"Generated Receipt ID: {receipt['id']}")


def view_receipts():
    display_receipts(get_all_receipts())


def search_receipt_records():
    keyword = input("\nEnter shop, category or keyword: ").strip()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    results = search_receipts(keyword)
    display_receipts(results)


def monthly_receipts():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month. Use YYYY-MM.")
        return

    display_receipts(filter_receipts_by_month(month))


def delete_receipt_record():
    try:
        receipt_id = int(input("Enter Receipt ID to delete: "))

        if receipt_id <= 0:
            print("Receipt ID must be positive.")
            return

    except ValueError:
        print("Please enter a valid receipt ID.")
        return

    confirmation = input(
        f"Are you sure you want to delete receipt {receipt_id}? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    if delete_receipt(receipt_id):
        print("Receipt deleted successfully.")
    else:
        print("Receipt ID not found.")


def show_monthly_report():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month. Use YYYY-MM.")
        return

    report = monthly_report(month)

    print(f"\n--- MONTHLY REPORT: {report['month']} ---")
    print(f"Number of Receipts: {report['receipt_count']}")
    print(f"Total Spending: ₹{report['total']:.2f}")

    print("\nCategory-wise Spending:")

    if not report["categories"]:
        print("No spending records found.")
    else:
        for category, amount in report["categories"].items():
            print(f"{category}: ₹{amount:.2f}")


def show_yearly_report():
    year = input("Enter year (YYYY): ").strip()

    if len(year) != 4 or not year.isdigit():
        print("Invalid year. Use YYYY.")
        return

    report = yearly_report(year)

    print(f"\n--- YEARLY REPORT: {report['year']} ---")
    print(f"Number of Receipts: {report['receipt_count']}")
    print(f"Total Spending: ₹{report['total']:.2f}")

    print("\nCategory-wise Spending:")

    if not report["categories"]:
        print("No spending records found.")
    else:
        for category, amount in report["categories"].items():
            print(f"{category}: ₹{amount:.2f}")


def main():
    initialize_storage()

    while True:
        print("\n==========================================")
        print("       PERSONAL EXPENSE RECEIPT MANAGER")
        print("==========================================")
        print("1. Add New Receipt")
        print("2. View All Receipts")
        print("3. Search Receipts")
        print("4. Filter Receipts by Month")
        print("5. Monthly Spending Report")
        print("6. Yearly Spending Report")
        print("7. Delete Receipt")
        print("8. Exit")
        print("==========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_new_receipt()
        elif choice == "2":
            view_receipts()
        elif choice == "3":
            search_receipt_records()
        elif choice == "4":
            monthly_receipts()
        elif choice == "5":
            show_monthly_report()
        elif choice == "6":
            show_yearly_report()
        elif choice == "7":
            delete_receipt_record()
        elif choice == "8":
            print("\nThank you for using the Receipt Manager!")
            break
        else:
            print("\nInvalid choice. Please select 1 to 8.")


if __name__ == "__main__":
    main()
