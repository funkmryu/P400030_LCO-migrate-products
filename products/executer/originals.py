import pandas as pd
from pprint import pprint
import numpy as np
import csv
import lib.tunnel
import lib.dbconnect

mediums = ['CD', 'DVD', 'DL', 'ST' ,'Resume', 'Binder', 'Apdx', 'Ticket', 'VST', 'SST', 'MBResume','Tool']

base_query = """
SELECT p.id as product_id,
	   p.name as product_name,
	   u.id as unit_id,
	   u.name as unit_name,
	   u.sku as unit_sku,
	   i.id as item_id,
	   i.name as item_name,
	   i.sku as item_sku,
	   i.embed_code as item_embed_code,
	   i.content_file_name as item_content_file_name,
	   i.medium as item_medium,
	   i.created_at as item_created_at,
	   i.updated_at as item_updated_at
FROM units u
inner join products p    on p.id = u.product_id
inner join unit_items ui on ui.unit_id = u.id
inner join items i       on ui.item_id = i.id
WHERE (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 0
) = {cd_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 1
) = {dvd_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 2
) = {dl_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 3
) = {st_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 4
) = {resume_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 5
) = {binder_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 6
) = {apdx_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 7
) = {ticket_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 8
) = {vst_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 9
) = {sst_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 10
) = {mbresume_cnt}
AND (
    SELECT COUNT(*) 
    FROM unit_items ui 
    JOIN items i ON ui.item_id = i.id 
    WHERE ui.unit_id = u.id AND i.medium = 11
) = {tool_cnt}
AND NOT EXISTS (
    SELECT *
    FROM unit_items ui
    JOIN items i ON ui.item_id = i.id
    WHERE ui.unit_id = u.id AND i.medium NOT IN ({medium_ids})
)
order by p.id, u.id, i.medium
"""

# 0でない要素のインデックスを返す
def nonzero_indices(arr):
    indices = []
    for i in range(len(arr)):
        if arr[i] != 0:
            indices.append(i)
    return indices

# 各要素をint型に変換する関数
def convert_to_int(element):
    if element == '':
        return 0
    else:
        return int(element)

# 構成別のクエリを生成
def generate_query(mediums):

    ids = ",".join(map(str, nonzero_indices(mediums)))

    return base_query.format(
        cd_cnt=mediums[0],
        dvd_cnt=mediums[1],
        dl_cnt=mediums[2],
        st_cnt=mediums[3],
        resume_cnt=mediums[4],
        binder_cnt=mediums[5],
        apdx_cnt=mediums[6], 
        ticket_cnt=mediums[7], 
        vst_cnt=mediums[8], 
        sst_cnt=mediums[9], 
        mbresume_cnt=mediums[10], 
        tool_cnt=mediums[11],
        medium_ids=ids
        )

# csvファイル内の文字要素のキャスト
def get_formatted_list(filename):
    with open(filename) as fp:
        reader = csv.reader(fp)
        next(reader)

        return [[convert_to_int(element) for element in row] for row in list(reader)]


def do_output(medium):
    for idx, row in enumerate(get_formatted_list('./resources/patterns/{}_patterns.csv'.format(medium))):
        filename = '{}_{}.csv'.format(medium, idx+1)

        with lib.tunnel.connect() as server:
            with lib.dbconnect.connect(server) as cur:
                cur.execute(generate_query(row))
                results = cur.fetchall()
                
                with open('./resources/originals/{}/{}'.format(medium, filename), mode='w', newline='') as file:
                    csv_writer = csv.writer(file)
                    csv_writer.writerow([desc[0] for desc in cur.description])
                    csv_writer.writerows(results)
                    
                    print(filename, 'done')

# 実行
do_output('dl')
do_output('st')
do_output('vst')
do_output('other')
