import sshtunnel
import csv
import pandas as pd
from pprint import pprint
from pymysql import cursors
from pymysql import connect

# クエリ
query = """
INSERT INTO dtb_digital_content (
    name,
    sku,
    main_embed_code,
    main_downloadable_file_name,
    resume_file_name,
    attached_tool_file_name,
    created_at,
    updated_at,
    discriminator_type
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 'digitalcontent')
"""

inputs = []

with open('./resources/compiles/compiled_digicons.csv', mode='r', newline='') as file:
    reader = csv.DictReader(file)
    inputs = list(reader)

# CSVファイルを読み込む
input_file = './resources/compiles/compiled_digicons.csv'  # 読み込むCSVファイルのパス
output_file = './merged_copy_digital_content_output.csv'  # 保存するCSVファイルのパス

# CSVをDataFrameに読み込む
df = pd.read_csv(input_file)
df['discriminator_type'] = 'digitalcontent'
df.to_csv(output_file, index=False)

with sshtunnel.SSHTunnelForwarder(
        ("52.194.184.70", 22),
        ssh_username="ec2-user", 
        ssh_pkey="/Users/nakamuraryusei/.ssh/prd-lco-jump", 
        remote_bind_address=("production-lco.cluster-c98eek64kacb.ap-northeast-1.rds.amazonaws.com", 3306)) as server:
    
    with connect(host="localhost",
            port=server.local_bind_port,
            user='QeHwywpYFm',
            password='OGs7LNA11KVThftkeeTQ',
            database='BH22k8vHjE',
            charset="utf8mb4",
            autocommit=True,
            cursorclass=cursors.DictCursor) as conn:

        with conn.cursor() as cur:
            cur.executemany(query, inputs)
            conn.commit()
