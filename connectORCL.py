import os
import oracledb

# ====================== CONFIGURATION ======================
# 👇 Change these to match your environment
TNS_ENTRY = "OPCONMES"  # The alias name in tnsnames.ora
USERNAME = "QUAL_TMC"
PASSWORD = "atmoqualTMC"

# Optional: specify the folder where tnsnames.ora is located
ORACLE_NET_DIR = r"C:\Databases\Oracle\TNS"  # e.g. path where tnsnames.ora resides
# ===========================================================

# ✅ FIX for ORA-01882 (timezone region not found)
os.environ["TZ"] = "Asia/Calcutta"

# ===========================================================
# Initialize Oracle client (optional; required only for thick mode)
# If you don’t have instant client, skip this line — thin mode works automatically
try:
    oracledb.init_oracle_client(config_dir=ORACLE_NET_DIR)
    print("✅ Oracle client initialized with config directory.")
except Exception as e:
    print("ℹ️ Skipping Oracle Client init (likely using thin mode):", e)

# # ===========================================================
# # Connect using TNS entry
# try:
#     print(f"\nConnecting to TNS alias '{TNS_ENTRY}'...")
#     connection = oracledb.connect(
#         user=USERNAME,
#         password=PASSWORD,
#         dsn=TNS_ENTRY
#     )

#     print("✅ Connected successfully!\n")

#     cursor = connection.cursor()

#     # Check DB and session timezone
#     cursor.execute("SELECT dbtimezone, sessiontimezone FROM dual")
#     tz_info = cursor.fetchall()
#     print("🕒 Timezone info:", tz_info)

#     # Sample query test
#     cursor.execute("SELECT sysdate FROM dual")
#     print("📅 Current DB time:", cursor.fetchone()[0])

# except oracledb.Error as e:
#     print("❌ Connection failed:", e)

# finally:
#     try:
#         cursor.close()
#         connection.close()
#         print("🔒 Connection closed.")
#     except Exception:
#         pass

# --- Connect to Oracle ---
try:
    conn = oracledb.connect(user=USERNAME, password=PASSWORD, dsn=TNS_ENTRY)
    cursor = conn.cursor()
    print("✅ Connected to Oracle database")

    # --- Run your query ---
    query = "SELECT * FROM results FETCH FIRST 1 ROWS ONLY"
    cursor.execute(query)

    # --- Fetch and display results ---
    columns = [col[0] for col in cursor.description]
    print(" | ".join(columns))
    print("--" * 80)

    for row in cursor.fetchall():
        print (row)
        print(" | ".join(str(r) for r in row))

except Exception as e:
    print("❌ Error:", e)

finally:
    try:
        cursor.close()
        conn.close()
        print("\n🔒 Connection closed.")
    except:
        pass