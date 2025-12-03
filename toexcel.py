 
import datetime
import pandas as pd 

def toExcel(df):
    # --- Create timestamped Excel file ---
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"SQL_Query_Result_{timestamp}.xlsx"

        # --- Write to Excel with formatting ---
    with pd.ExcelWriter(output_file, engine="xlsxwriter") as writer:
            df.to_excel(writer, index=False, sheet_name="QueryResult")

            workbook = writer.book
            worksheet = writer.sheets["QueryResult"]

            # --- Format header ---
            header_format = workbook.add_format({
                "bold": True,
                "text_wrap": True,
                "valign": "top",
                "fg_color": "#4F81BD",  # blue header
                "font_color": "white",
                "border": 1
            })

            # Apply formatting to header
            for col_num, value in enumerate(df.columns.values):
                worksheet.write(0, col_num, value, header_format)

            # --- Auto-adjust column width ---
            for i, col in enumerate(df.columns):
                column_len = max(df[col].astype(str).map(len).max(), len(col)) + 2
                worksheet.set_column(i, i, column_len)

            print(f"📘 Data exported beautifully to: {output_file}")