import polars as pl
import pathlib

SALES_FOLDER = pathlib.Path('sales/')

tables = []
for path in sorted(SALES_FOLDER.glob("*.xlsx")):
    if(path.name.startswith('~$')):
        continue
    table = pl.read_excel(path)
    tables.append(table)

all_tables = pl.concat(tables) 
# all_tables.write_excel('sales/all_tables.xlsx')