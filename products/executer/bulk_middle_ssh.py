import sshtunnel
import csv
import pandas as pd
from pprint import pprint
from pymysql import cursors, connect

# クエリ
query = """
INSERT INTO dtb_digital_content_product_class (
    product_class_id,
    digital_content_id,
    discriminator_type
    ) VALUES (%s, %s, 'digitalcontentproductclass')
"""

inputs = []

with open('./merged.csv', mode='r', newline='') as file:
    reader = csv.reader(file)
    header = next(reader)
    
    for row in reader:
        inputs.append([int(row[0]), int(row[3])])
        
# CSVファイルを読み込む
input_file = './merged_only_need_ids.csv'  # 読み込むCSVファイルのパス
output_file = './merged_copy_middle_output.csv'  # 保存するCSVファイルのパス

# CSVをDataFrameに読み込む
df = pd.read_csv(input_file)
df['discriminator_type'] = 'digitalcontentproductclass'
df.to_csv(output_file, index=False)

print(f"CSVファイルに'discriminator_type'列を追加し、'{output_file}'に保存しました。")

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