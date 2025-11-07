import csv
import pandas as pd

# コンパイル済みファイルの読み込み
with open('./resources/compiles/compiled_digicons_s3.csv') as f:
    reader = csv.DictReader(f)

    # ItemID:デジコンIDリストの出力
    with open('./resources/mappings/item_sku_digicon_id.csv', mode='w', newline='') as file:
        csv_writer = csv.writer(file)
        csv_writer.writerow(['item_sku', 'digital_content_id'])
        
        for idx, row in enumerate(reader, 1):
            csv_writer.writerow([row['main_sku'], idx])

# デジコン側のマッピング
df = pd.read_csv('./resources/mappings/item_sku_digicon_id.csv', encoding='utf-8')
df_2 = pd.read_csv('./resources/mappings/unit_sku_item_sku.csv', encoding='utf-8')
dc_side = pd.merge(df, df_2, on='item_sku')

# 商品側のマッピング
df_3 = pd.read_csv('./resources/mappings/product_class_id_unit_sku.csv', encoding='utf-8')
final = pd.merge(df_3, dc_side, on='unit_sku')

# 除外したいカラム名
exclude_columns = ['unit_sku', 'item_sku']

# 除外するカラムを削除した新しいデータフレームを作成
excluded = final.drop(columns=exclude_columns)

# 追加カラム
excluded['discriminator_type'] = 'digitalcontentproductclass'

# 出力
excluded.to_csv("middle_table_data.csv", index=False)
