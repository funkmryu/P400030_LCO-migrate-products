import csv
from lib import dbconnect
from lib import tunnel
from pprint import pprint

compiled_skus = []
prd_data = []

# 整形後データから
with open('./resources/compiles/compiled_digicons.csv') as f:
    reader = csv.reader(f)
    next(reader)
        
    for row in reader:
        compiled_skus.append(row[1])

query = """
select i.sku
from items i
where i.medium = 2
or i.medium = 3
or i.medium = 8
"""

# items から
with tunnel.connect() as server:
    with dbconnect.connect(server) as cur:
        cur.execute(query)
        results = cur.fetchall()
        
        for result in results:
            prd_data.append(result[0])

# pprint(prd_data)
# pprint(compiled_skus)
for pr in prd_data:
    if pr not in compiled_skus:
        pprint(pr)
