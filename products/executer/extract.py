import glob
import csv
from lib import convert
from pprint import pprint
from collections import defaultdict

def extract(medium):
    for i in range(len(glob.glob('./resources/originals/{m}/{m}_*'.format(m=medium)))):
        print('exracting {}'.format(medium), i + 1)
        output = []
        compose = convert.convert('{}_{}.csv'.format(medium, i+1), medium)

        # デジコンデータの整形
        for key, items in compose.items():
            for item in items:
                digicon = {}
                main   = item['main']
                resume = item.get('resume', {})

                digicon['unit_id'] = main['unit_id']
                digicon['unit_sku'] = main['unit_sku']
                digicon['main_item_id'] = main['item_id']
                digicon['name'] = main['item_name']
                digicon['main_sku'] = main['item_sku']
                digicon['created_at'] = main['item_created_at']
                digicon['updated_at'] = main['item_updated_at']
                digicon['main_downloadable_file_name'] = main.get('item_content_file_name', '')
                digicon['main_embed_code']  = main.get('item_embed_code')
                digicon['resume_item_id'] = resume.get('item_id')
                digicon['resume_sku'] = resume.get('item_sku')
                digicon['resume_file_name'] = resume.get('item_content_file_name', '')

                if item.get('attached'): # attached_tool が存在する場合のみ
                    digicon['attached_tool_item_id'] = item['attached'].get('item_id', '')
                    digicon['attached_tool_sku'] = item['attached'].get('item_sku', '')
                    digicon['attached_tool_file_name'] = item['attached'].get('item_content_file_name', '')

                output.append(digicon)

        # データをCSVファイルに書き込む
        with open('./resources/digicons/{m}/outputs_{m}_{s}.csv'.format(m=medium, s=i+1), 'w') as f:
            writer = csv.writer(f)
            writer.writerow([
                "unit_id",
                "unit_sku",
                "main_item_id",
                "name",
                "main_sku",
                'main_embed_code',
                'main_downloadable_file_name',
                'resume_item_id',
                'resume_sku',
                'resume_file_name',
                'attached_tool_sku',
                'attached_tool_item_id',
                'attached_tool_file_name',
                'created_at',
                'updated_at'
                ])

            for digicon in output:
                writer.writerow([
                    digicon['unit_id'],
                    digicon['unit_sku'],
                    digicon['main_item_id'],
                    digicon['name'],
                    digicon['main_sku'],
                    digicon['main_embed_code'],
                    digicon['main_downloadable_file_name'],
                    digicon['resume_item_id'],
                    digicon['resume_sku'],
                    digicon['resume_file_name'],
                    digicon.get('attached_tool_sku'),
                    digicon.get('attached_tool_item_id'),
                    digicon.get('attached_tool_file_name'),
                    digicon['created_at'],
                    digicon['updated_at']
                    ])

        pprint('--------------------------------------------')

# 実行
extract('dl')
extract('st')
extract('vst')
extract('other')
