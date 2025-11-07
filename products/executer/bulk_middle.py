import mysql.connector
import csv
from pprint import pprint

# ローカル用
local_config = {
    'user': 'dbuser',
    'password': 'secret',
    'host': 'localhost',  # ホスト名
    'database': 'eccubedb',  # データベース名
    'port': '3306',  # MySQLのポート番号
    'raise_on_warnings': True
}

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

try:
    with mysql.connector.connect(**local_config) as conn:
        if conn.is_connected():
            cursor = conn.cursor()

            cursor.executemany(query, inputs)

            # 変更を確定
            conn.commit()

            # カーソルと接続を閉じる
            cursor.close()
            print('Data inserted successfully.')
except mysql.connector.Error as err:
    print(f"Error: {err}")

