import pandas as pd
from fpdf import FPDF

# Read CSV File
data = pd.read_csv("sample_data.csv")

# Analysis
total_sales = data["Sales"].sum()
average_sales = data["Sales"].mean()
max_sales = data["Sales"].max()

# Create PDF
pdf = FPDF()
pdf.add_page()

pdf.set_font("Arial", "B", 16)
pdf.cell(200, 10, "Sales Analysis Report", ln=True, align="C")

pdf.ln(10)

pdf.set_font("Arial", size=12)

pdf.cell(200, 10, f"Total Sales: {total_sales}", ln=True)
pdf.cell(200, 10, f"Average Sales: {average_sales:.2f}", ln=True)
pdf.cell(200, 10, f"Maximum Sales: {max_sales}", ln=True)

pdf.ln(10)

pdf.cell(200, 10, "Sales Records", ln=True)

for index, row in data.iterrows():
    pdf.cell(
        200,
        10,
        f"{row['Product']} - {row['Sales']}",
        ln=True
    )

pdf.output("Sample_Report.pdf")

print("PDF Report Generated Successfully")
