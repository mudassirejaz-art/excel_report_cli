import pandas as pd
from db import get_connection

def generate_excel_report(output_file="report.xlsx"):
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM sales", conn)
    df.to_excel(output_file, index=False)
    print(f"✅ Report generated: {output_file}")
