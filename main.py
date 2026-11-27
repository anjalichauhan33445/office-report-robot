import polars as pl
import pathlib
import matplotlib.pyplot as plt

SALES_FOLDER = pathlib.Path('sales')
OUTPUT_FOLDER = pathlib.Path('Output')
OUTPUT_FOLDER.mkdir(exist_ok=True)

tables = []
for path in sorted(SALES_FOLDER.glob("*.xlsx")):
    if(path.name.startswith('~$')):
        continue
    table = pl.read_excel(path)
    tables.append(table)

all_tables = pl.concat(tables) 

all_tables = all_tables.with_columns(Revenue = pl.col('Units')*pl.col('Unit Price'))
revenue_region = all_tables.group_by('Region').agg(pl.col('Units','Revenue').sum())
revenue_region = revenue_region.sort('Revenue',descending = True)
revenue_product = all_tables.group_by('Product').agg(pl.col('Units','Revenue').sum())
revenue_product = revenue_product.sort('Revenue',descending = True)


plt.bar(revenue_region['Region'],revenue_region['Revenue'])
plt.savefig(OUTPUT_FOLDER/'revenue_by_region.png')
