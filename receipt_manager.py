from datetime import date, datetime
from storage import load_receipts, save_receipts


def add_receipt(shop_name, category, amount, purchase_date, description):
    receipts = load_receipts()

    receipt_id = max(
        (receipt.get("id", 0) for receipt in receipts),
        default=0
    ) + 1

    receipt = {
        "id": receipt_id,
        "shop_name": shop_name,
        "category": category,
        "amount": round(amount, 2),
        "purchase_date": purchase_date,
        "description": description
    }

    receipts.append(receipt)
    save_receipts(receipts)

    return receipt


def get_all_receipts():
    return sorted(
        load_receipts(),
        key=lambda receipt: receipt["purchase_date"],
        reverse=True
    )


def search_receipts(keyword):
    keyword = keyword.casefold()

    return [
        receipt for receipt in get_all_receipts()
        if keyword in receipt["shop_name"].casefold()
        or keyword in receipt["category"].casefold()
        or keyword in receipt["description"].casefold()
    ]


def filter_receipts_by_month(month):
    return [
        receipt for receipt in get_all_receipts()
        if receipt["purchase_date"].startswith(month)
    ]


def delete_receipt(receipt_id):
    receipts = load_receipts()

    updated_receipts = [
        receipt for receipt in receipts
        if receipt["id"] != receipt_id
    ]

    if len(updated_receipts) == len(receipts):
        return False

    save_receipts(updated_receipts)
    return True


def validate_purchase_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def get_today():
    return date.today().isoformat()
