import pyodbc
import pandas as pd
import datetime

# --- Handle datetimeoffset columns ---
def handle_datetimeoffset(dto_value):
    if dto_value is None:
        return None
    if isinstance(dto_value, bytes):
        try:
            dto_value = dto_value.decode("utf-8")
        except UnicodeDecodeError:
            dto_value = dto_value.decode("latin-1", errors="ignore")
    dto_value = dto_value.strip()
    try:
        return datetime.datetime.strptime(dto_value[:26], "%Y-%m-%d %H:%M:%S.%f")
    except Exception:
        return dto_value

# --- SQL Server connection settings ---
server = r"BAND-C-00164\SQLEXPRESS"
database = "LineControlDB"
driver = 'ODBC Driver 17 for SQL Server'  # or 17
query = "SELECT TOP (1) * FROM [LineControlDB].[dbo].[Parts]"  # your query here

conn_str = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
)

try:
    conn = pyodbc.connect(conn_str)
    conn.add_output_converter(-155, handle_datetimeoffset)
    print("✅ Connected successfully!")

    # Fetch data into pandas DataFrame
    df = pd.read_sql(query, conn)
    print(df)

    # Export to Excel with timestamp
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"SQL_Query_Result_{timestamp}.xlsx"
    df.to_excel(output_file, index=False)
    print(f"📘 Data exported to: {output_file}")

except Exception as e:
    print("❌ Connection or query failed:", e)

finally:
    try:
        conn.close()
    except:
        pass
