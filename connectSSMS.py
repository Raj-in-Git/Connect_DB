import pyodbc
import datetime
import pandas as pd 
import toexcel


# --- Handle datetimeoffset (SQL type -155) ---
def handle_datetimeoffset(dto_value):
    if dto_value is None:
        return None

    if isinstance(dto_value, bytes):
        # Decode safely — fallback to latin-1 if utf-8 fails
        try:
            dto_value = dto_value.decode("utf-8")
        except UnicodeDecodeError:
            dto_value = dto_value.decode("latin-1", errors="ignore")

    dto_value = dto_value.strip()

    # Try parsing common datetimeoffset formats
    try:
        return datetime.datetime.strptime(dto_value[:26], "%Y-%m-%d %H:%M:%S.%f")
    except ValueError:
        try:
            return datetime.datetime.strptime(dto_value.split('+')[0], "%Y-%m-%d %H:%M:%S")
        except Exception:
            return dto_value  # fallback: return raw string if parsing fails

# Connection parameters
server = r"BAND-C-00164\SQLEXPRESS"  # Example: "192.168.1.100" or "DESKTOP\\SQLEXPRESS"
database = "LineControlDB"
# Preferred driver (check using pyodbc.drivers())
driver = "ODBC Driver 17 for SQL Server"



# Build connection string
conn_str = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
)



try:
    # ✅ connect() returns a connection object
    conn = pyodbc.connect(conn_str)
    
    # ✅ Apply the converter to the *connection*, not the string
    conn.add_output_converter(-155, handle_datetimeoffset)

    cursor = conn.cursor()
    if (cursor):
        print("✅ Connected to SQL Server (Windows Authentication)")

    

    query = "SELECT TOP (1) * FROM [LineControlDB].[dbo].[Parts]"

    # execute query
    cursor.execute(query)
    for row in cursor.fetchall():
        print(row)

    # --- Fetch data into Pandas ---
    df = pd.read_sql(query, conn)
    print(f"✅ Query executed. {len(df)} rows fetched.")
    
    toexcel.toExcel(df)

except Exception as e:
    print("❌ Connection error:", e)

finally:
    try:
        cursor.close()
        conn.close()
    except:
        pass







