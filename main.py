import csv
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed_sales.csv"


def extract_data():
    """Extract sales data from a CSV file."""
    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def transform_data(data):
    """Calculate total sales for each order."""
    processed_data = []

    for row in data:
        quantity = int(row["quantity"])
        price = float(row["price"])

        total_sales = quantity * price

        processed_data.append({
            "order_id": row["order_id"],
            "customer_name": row["customer_name"],
            "product": row["product"],
            "quantity": quantity,
            "price": price,
            "total_sales": round(total_sales, 2)
        })

    return processed_data


def load_data(data):
    """Save processed sales data to a CSV file."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "order_id",
            "customer_name",
            "product",
            "quantity",
            "price",
            "total_sales"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def main():
    print("Starting Python ETL Pipeline...")

    raw_data = extract_data()
    print(f"Extracted {len(raw_data)} records.")

    processed_data = transform_data(raw_data)
    print("Data transformation completed.")

    load_data(processed_data)
    print("Processed data saved successfully!")

    total_revenue = sum(row["total_sales"] for row in processed_data)
    print(f"Total Revenue: ${total_revenue:.2f}")


if __name__ == "__main__":
    main()  