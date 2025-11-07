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
    reader = csv.reader(file)
    header = next(reader)
    inputs = list(reader)

try:
    with mysql.connector.connect(**local_config) as conn:
        if conn.is_connected():
            cursor = conn.cursor()

            cursor.executemany(query, inputs)

            conn.commit()  # 変更を確定

            cursor.close() # カーソルと接続を閉じる
            print('Data inserted successfully.')
except mysql.connector.Error as err:
    print(f"Error: {err}")
