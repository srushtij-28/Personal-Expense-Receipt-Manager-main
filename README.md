
# Personal Expense Receipt Manager

A Python command-line application for maintaining purchase receipt records and tracking personal spending.

## Features

- Add purchase receipts.
- Automatically generate receipt IDs.
- View all receipts.
- Search by shop name, category or description.
- Filter receipts by month.
- Generate monthly spending reports.
- Generate yearly spending reports.
- View category-wise spending.
- Delete receipt records.
- Store records in JSON.

## Technologies Used

- Python 3
- JSON
- File Handling
- Functions
- Modules
- Exception Handling
- Date and Time

## Project Structure

```text
Personal_Expense_Receipt_Manager/
│
├── main.py
├── receipt_manager.py
├── storage.py
├── reports.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── data/
    └── receipts.json
```

## Installation

1. Install Python 3.10 or later.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.

## Run the Project

```bash
python main.py
```

No external packages are required.

## Example Workflow

1. Select Add New Receipt.
2. Enter shop name: ABC Supermarket.
3. Enter category: Grocery.
4. Enter description: Monthly grocery shopping.
5. Enter amount: 2500.
6. Enter purchase date or press Enter for today's date.
7. View All Receipts to see the saved record.
8. Search for Grocery to find matching records.
9. Generate a monthly report to calculate spending.

## Sample Receipt

```text
===========================================
              RECEIPT RECORDS
===========================================

Receipt ID : 1
Shop       : ABC Supermarket
Category   : Grocery
Amount     : ₹2500.00
Date       : 2026-12-01
Description: Monthly grocery shopping

-------------------------------------------
Total Receipts: 1
Total Amount  : ₹2500.00
```

## Future Improvements

- Upload receipt images.
- Generate PDF receipt reports.
- Export records to Excel.
- Add a Tkinter graphical interface.
- Add receipt editing functionality.
- Display monthly spending charts.

## Data Storage

Receipt records are saved locally in `data/receipts.json`.

The JSON file is excluded from Git to help protect personal purchase information.

## Author

Python Developer

