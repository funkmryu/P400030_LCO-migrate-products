import csv
import glob
import lib.rename as rename
from datetime import datetime
from pprint import pprint

def get_rows(input_file, meidum):
    with open('./resources/digicons/' + meidum + '/' + input_file, 'r', newline='') as infile:
        reader = csv.DictReader(infile)
        rows = list(reader)

    return rows


def remove_microseconds(date_string):
    try:
        date_time_obj = datetime.strptime(date_string, '%Y-%m-%d %H:%M:%S.%f')
        new_date_string = date_time_obj.strftime('%Y-%m-%d %H:%M:%S')
    except ValueError:
        return date_string

    return new_date_string


def get_records_by_(medium):
    lst = []
    for i in range(len(glob.glob('./resources/digicons/{m}/outputs_{m}_*'.format(m=medium)))):
        for record in get_rows('outputs_{}_{}.csv'.format(medium, i+1), medium):
            
            # ミリ秒を消す
            record['created_at'] = remove_microseconds(record['created_at'])
            record['updated_at'] = remove_microseconds(record['updated_at'])
            
            lst.append(record)

    return lst

# 媒体ごとの全件取得
dl_lst  = get_records_by_('dl')
st_lst  = get_records_by_('st')
vst_lst = get_records_by_('vst')
other_lst = get_records_by_('other')

# 入れ子ならないないように追加
dl_lst.extend(st_lst)
dl_lst.extend(vst_lst)
dl_lst.extend(other_lst)

# ソート
dl_lst.sort(key=lambda row: datetime.strptime(row['created_at'], '%Y-%m-%d %H:%M:%S'))

# 重複の削除
simplified = []
for r in dl_lst:
    unique = True
    for s in simplified:
        if s['main_sku'] == r['main_sku'] and s['created_at'] == r['created_at']:
            unique = False
    
    if unique:
        simplified.append(r)

# テーブル投入用
with open('./resources/compiles/compiled_digicons.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerow([
        "name",
        "sku",
        'main_embed_code',
        'main_downloadable_file_name',
        'resume_file_name',
        'attached_tool_file_name',
        'created_at',
        'updated_at'
    ])

    for digicon in simplified:
        writer.writerow([
            digicon['name'],
            digicon['main_sku'],
            digicon['main_embed_code'],
            rename.rename_download(digicon['main_sku'], digicon['main_downloadable_file_name']),
            rename.rename_resume(digicon['resume_sku'], digicon['resume_file_name']),
            digicon.get('attached_tool_file_name'),
            digicon['created_at'],
            digicon['updated_at']
        ])

# S3アップロード用
with open('./resources/compiles/compiled_digicons_s3.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerow([
        'main_item_id',
        'main_sku',
        'main_downloadable_file_name',
        'main_downloadable_file_rename',
        'resume_sku',
        'resume_item_id',
        'resume_file_name',
        'resume_file_rename',
        'attached_tool_sku',
        'attached_tool_item_id',
        'attached_tool_file_name'
    ])

    for digicon in simplified:
        writer.writerow([
            digicon['main_item_id'],
            digicon['main_sku'],
            digicon['main_downloadable_file_name'],
            rename.rename_download(digicon['main_sku'], digicon['main_downloadable_file_name']),
            digicon['resume_sku'],
            digicon['resume_item_id'],
            digicon['resume_file_name'],
            rename.rename_resume(digicon['resume_sku'], digicon['resume_file_name']),
            digicon.get('attached_tool_sku'),
            digicon.get('attached_tool_item_id'),
            digicon.get('attached_tool_file_name')
        ])
