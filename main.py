import argparse
from db import create_sample_table
from report_generator import generate_excel_report

def main():
    parser = argparse.ArgumentParser(description="Excel Report CLI Tool")
    parser.add_argument("--init-db", action="store_true", help="Initialize the database")
    parser.add_argument("--generate", action="store_true", help="Generate Excel report")
    
    args = parser.parse_args()

    if args.init_db:
        create_sample_table()
        print("✅ Database initialized.")
    elif args.generate:
        generate_excel_report()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()