import polars as pl
import pathlib
import matplotlib.pyplot as plt
from fpdf import FPDF
from datetime import date
import emailer

SALES_FOLDER = pathlib.Path('sales')
OUTPUT_FOLDER = pathlib.Path('output')
OUTPUT_FOLDER.mkdir(exist_ok=True)

tables = []
for path in sorted(SALES_FOLDER.glob("*.xlsx")):
    if(path.name.startswith('~$')):
        continue
    table = pl.read_excel(path)
    tables.append(table)

all_tables = pl.concat(tables) 

# calculate totals
all_tables = all_tables.with_columns(Revenue = pl.col('Units')*pl.col('Unit Price'))
revenue_region = all_tables.group_by('Region').agg(pl.col('Units','Revenue').sum())
revenue_region = revenue_region.sort('Revenue',descending = True)
revenue_product = all_tables.group_by('Product').agg(pl.col('Units','Revenue').sum())
revenue_product = revenue_product.sort('Revenue',descending = True)

# creating the graph
bar = plt.bar(revenue_region['Region'],revenue_region['Revenue'])
plt.bar_label(bar,fmt='{:,.0f}')
plt.title('Revenue by Region')
plt.ylabel('Revenue')
plt.xlabel('Region')
plt.gca().yaxis.set_major_formatter('{x:,.0f}')
plt.gca().spines[['top','right']].set_visible(False)
plt.tight_layout()

chart_path = OUTPUT_FOLDER/'revenue_by_region.png'
plt.savefig(chart_path)


# creating PDF
pdf = FPDF()

pdf.add_page()

start = all_tables['Date'].min()
end = all_tables['Date'].max()
title = f"Sales Report: {start:%d %b} to {end:%d %b %Y}"
subtitle = f"Created on {date.today(): %d %b %Y} by the report robot."

pdf.set_font(family="Helvetica", style='B', size = 20)
pdf.cell(text = title,new_x='LMARGIN', new_y='NEXT')

pdf.set_font(family="Helvetica", size = 11)
pdf.cell(text= subtitle)
pdf.ln(12)

pdf.set_font(family="Helvetica", style='B', size=14)
pdf.cell(text = "Revenue by Region",new_x="LMARGIN",new_y="NEXT")
pdf.ln(2)


# creating pdf table (revenue by region)
pdf.set_font(family="Helvetica", size=11)
with pdf.table(text_align = ('LEFT', 'RIGHT', 'RIGHT')) as pdf_table:
    header = pdf_table.row()
    for name in revenue_region.columns:
        header.cell(text = name)
    for name, unit,revenue in revenue_region.iter_rows():
        row = pdf_table.row()
        row.cell(str(name))
        row.cell(str(unit))
        row.cell(str(f"{revenue: ,.2f}"))

pdf.ln(8)

# display chart in the pdf
pdf.image(chart_path,w=pdf.epw, h=120,keep_aspect_ratio=True)


pdf.set_font(family="Helvetica", style='B', size=14)
pdf.cell(text = "Revenue by Product",new_x="LMARGIN",new_y="NEXT")
pdf.ln(2)


# revenue by product
pdf.set_font(family="Helvetica", size=11)
with pdf.table(text_align = ('LEFT', 'RIGHT', 'RIGHT')) as pdf_table:
    header = pdf_table.row()
    for name in revenue_product.columns:
        header.cell(text = name)
    for name, unit,revenue in revenue_product.iter_rows():
        row = pdf_table.row()
        row.cell(str(name))
        row.cell(str(unit))
        row.cell(str(f"{revenue: ,.2f}"))


pdf_path = pathlib.Path('output/report.pdf')        
pdf.output(pdf_path)

# send mail 
mail_receiver = emailer.EMAIL_ADDRESS
body = """
Hi,
The Weekly Sales Report is Attached.
Thank You!
"""
emailer.send_email(to=mail_receiver, subject=title, body=body,attachment=pdf_path)




