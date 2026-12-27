import csv
import sqlite3
from pathlib import Path


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

INPUT_FILE = DATA_DIR / "sales_data.csv"
OUTPUT_FILE = DATA_DIR / "processed_sales.csv"
DATABASE_FILE = DATA_DIR / "sales.db"


# ==========================================
# STEP 1: EXTRACT DATA
# ==========================================

def extract_data():
    """Extract sales data from CSV file."""

    print("Extracting sales data...")

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    print(f"Extracted {len(data)} records.")

    return data


# ==========================================
# STEP 2: TRANSFORM DATA
# ==========================================

def transform_data(data):
    """Clean and transform sales data."""

    print("Transforming sales data...")

    processed_data = []

    for row in data:

        order_id = int(row["order_id"])
        customer_name = row["customer_name"].strip()
        product = row["product"].strip()

        quantity = int(row["quantity"])
        price = float(row["price"])

        total_sales = round(quantity * price, 2)

        processed_data.append({
            "order_id": order_id,
            "customer_name": customer_name,
            "product": product,
            "quantity": quantity,
            "price": price,
            "total_sales": total_sales
        })

    print("Data transformation completed.")

    return processed_data


# ==========================================
# STEP 3: LOAD DATA INTO CSV
# ==========================================

def load_to_csv(data):
    """Save processed sales data into CSV."""

    print("Saving processed data to CSV...")

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "order_id",
        "customer_name",
        "product",
        "quantity",
        "price",
        "total_sales"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(data)

    print("Processed CSV file created successfully!")


# ==========================================
# STEP 4: LOAD DATA INTO SQLITE DATABASE
# ==========================================

def load_to_database(data):
    """Store processed sales data in SQLite."""

    print("Connecting to SQLite database...")

    with sqlite3.connect(DATABASE_FILE) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                order_id INTEGER PRIMARY KEY,
                customer_name TEXT,
                product TEXT,
                quantity INTEGER,
                price REAL,
                total_sales REAL
            )
        """)

        for row in data:

            cursor.execute("""
                INSERT OR REPLACE INTO sales
                (
                    order_id,
                    customer_name,
                    product,
                    quantity,
                    price,
                    total_sales
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                row["order_id"],
                row["customer_name"],
                row["product"],
                row["quantity"],
                row["price"],
                row["total_sales"]
            ))

        connection.commit()

    print("Sales data loaded into SQLite successfully!")


# ==========================================
# STEP 5: VERIFY SQLITE DATABASE
# ==========================================

def verify_database():
    """Verify records stored in SQLite."""

    print("\nVerifying SQLite database...")

    with sqlite3.connect(DATABASE_FILE) as connection:

        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM sales")
        total_records = cursor.fetchone()[0]

        cursor.execute("SELECT SUM(total_sales) FROM sales")
        total_revenue = cursor.fetchone()[0] or 0

    print(f"Database Records: {total_records}")
    print(f"Database Revenue: ${total_revenue:.2f}")

    return total_records, total_revenue


# ==========================================
# STEP 6: GENERATE SALES REPORT
# ==========================================

def generate_report(data):
    """Generate a summary of sales."""

    print("\n========== SALES REPORT ==========")

    total_orders = len(data)

    total_revenue = sum(
        row["total_sales"] for row in data
    )

    print(f"Total Orders: {total_orders}")
    print(f"Total Revenue: ${total_revenue:.2f}")

    print("==================================")


# ==========================================
# MAIN PIPELINE
# ==========================================

def main():

    print("\nStarting Python Data Engineering Pipeline...\n")

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Extract
    raw_data = extract_data()

    # Transform
    processed_data = transform_data(raw_data)

    # Load into CSV
    load_to_csv(processed_data)

    # Load into SQLite
    load_to_database(processed_data)

    # Verify SQLite database
    db_records, db_revenue = verify_database()

    # Generate report
    generate_report(processed_data)

    # Check database results against processed data
    expected_records = len(processed_data)
    expected_revenue = round(
        sum(row["total_sales"] for row in processed_data), 2
    )

    if (
        db_records != expected_records
        or round(db_revenue, 2) != expected_revenue
    ):
        raise ValueError(
            "Database verification failed: "
            "stored totals do not match processed data."
        )

    print("\nETL Pipeline completed successfully!")


if __name__ == "__main__":
    main()