import pandas as pd
import os
import sys

def load_file(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in ['.xlsx', '.xls']:
        return pd.read_excel(path, engine='openpyxl'), 'xlsx'
    elif ext == '.csv':
        return pd.read_csv(path), 'csv'
    else:
        raise ValueError("Unsupported file type. Use .xlsx or .csv")

def save_file(df, input_path, out_ext):
    base = os.path.basename(input_path)
    name = "cleaned_" + base
    if out_ext == 'xlsx':
        df.to_excel(name, index=False, engine='openpyxl')
    else:
        df.to_csv(name, index=False)
    return name

def main():
    file_name = input("Enter Excel/CSV file name (with extension): ").strip()
    if not os.path.exists(file_name):
        print("❌ File not found. Put the file inside this project folder and type the exact name.")
        sys.exit(1)

    try:
        df, ext = load_file(file_name)
    except Exception as e:
        print("Error loading file:", e)
        sys.exit(1)

    print("\nOriginal shape:", df.shape)

    # Ask user if they want to specify columns to consider for duplicates
    cols = input("Enter column names to check duplicates (comma separated), or press Enter to use all columns: ").strip()
    subset = [c.strip() for c in cols.split(",")] if cols else None

    # Drop duplicates
    before_dup = df.shape[0]
    df = df.drop_duplicates(subset=subset, keep='first')
    after_dup = df.shape[0]

    # Drop rows that are completely empty
    before_dropna = df.shape[0]
    df = df.dropna(how='all')
    after_dropna = df.shape[0]

    out_file = save_file(df, file_name, ext)
    print(f"\n✅ Cleaned file saved as: {out_file}")
    print("Rows before duplicates removed:", before_dup)
    print("Rows after duplicates removed:", after_dup)
    print("Rows after dropping empty rows:", after_dropna)
    print("\nDone.")

if __name__ == "__main__":
    main()
