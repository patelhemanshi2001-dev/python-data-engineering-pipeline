# Python Data Engineering ETL Pipeline

## Project Overview

This project demonstrates an end-to-end Extract, Transform, Load (ETL) pipeline developed using Python and SQLite.

The pipeline reads sales data from a CSV file, transforms the records, calculates total sales, stores processed data in SQLite, and generates a sales summary report.

## Technologies Used

- Python
- SQLite
- SQL
- CSV
- Git
- GitHub
- Visual Studio Code

## Project Features

- Extract sales records from CSV files
- Clean customer and product names
- Calculate total sales for each order
- Export processed data to CSV
- Store sales records in SQLite
- Verify database record counts and revenue
- Generate a sales summary report

## Project Structure

```text
python-data-engineering-pipeline/
|
|-- main.py
|-- README.md
|
|-- data/
    |-- sales_data.csv
    |-- processed_sales.csv
    |-- sales.db
```

## ETL Workflow

### 1. Extract
Reads raw sales data from `data/sales_data.csv`.

### 2. Transform
- Converts quantity and price to numeric values
- Removes extra spaces from customer and product names
- Calculates total sales using:

`total_sales = quantity * price`

### 3. Load
- Saves transformed data to `processed_sales.csv`
- Stores processed records in a SQLite database

### 4. Validate
Uses SQL queries to check:
- Total number of records
- Total sales revenue

### 5. Report
Displays a summary of orders and revenue.

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in Visual Studio Code.
4. Run:

```bash
python main.py
```

No additional Python packages are required.

## Example Output

```text
Starting Python Data Engineering Pipeline...

Extracted 10 records.
Data transformation completed.
Processed CSV file created successfully!
Sales data loaded into SQLite successfully!

Database Records: 10
Database Revenue: $2700.00

Total Orders: 10
Total Revenue: $2700.00

ETL Pipeline completed successfully!
```

## Future Improvements

- Cloud storage integration
- Automated pipeline scheduling
- Data quality checks
- Error handling and logging
- Cloud deployment

## Author

Hemanshi Patel

GitHub: https://github.com/patelhemanshi2001-devsss