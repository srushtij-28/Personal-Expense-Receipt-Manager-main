from storage import load_receipts


def calculate_total(receipts):
    return round(
        sum(receipt["amount"] for receipt in receipts),
        2
    )


def get_category_summary(receipts):
    summary = {}

    for receipt in receipts:
        category = receipt["category"]
        summary[category] = (
            summary.get(category, 0) + receipt["amount"]
        )

    return {
        category: round(amount, 2)
        for category, amount in sorted(summary.items())
    }


def monthly_report(month):
    receipts = [
        receipt for receipt in load_receipts()
        if receipt["purchase_date"].startswith(month)
    ]

    return {
        "month": month,
        "receipt_count": len(receipts),
        "total": calculate_total(receipts),
        "categories": get_category_summary(receipts)
    }


def yearly_report(year):
    receipts = [
        receipt for receipt in load_receipts()
        if receipt["purchase_date"].startswith(year)
    ]

    return {
        "year": year,
        "receipt_count": len(receipts),
        "total": calculate_total(receipts),
        "categories": get_category_summary(receipts)
    }
