import csv
import subprocess


def generate_source_key(item_id, filename):
    filled_id = item_id.zfill(6)
    
    return '../s3/items/contents/000/{}/{}/original/{}'.format(filled_id[0:3], filled_id[3:6], filename)


def generate_target_key(id, type, filename):
    return 's3://prod-lco.legacy-cloud.net.download/digital_contents/{}/{}/{}'.format(id, type, filename)


def copy_to(source, target):
    # 移行先S3を切り替えるには profile を変更する
    subprocess.run(['aws', '--profile', 'Production-LCO', 's3', 'cp', source, target])


# 移行実施
with open('./resources/compiles/compiled_digicons_s3.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    
    for idx, row in enumerate(reader, 1):
        print('-------', idx, '---------')
        if row['main_downloadable_file_name']:
            source = generate_source_key(row['main_item_id'], row['main_downloadable_file_name'])
            target = generate_target_key(idx, 'download', row['main_downloadable_file_rename'])
            copy_to(source, target)
        
        if row['resume_file_name']:
            source = generate_source_key(row['resume_item_id'], row['resume_file_name'])
            target = generate_target_key(idx, 'resume', row['resume_file_rename'])
            copy_to(source, target)
            
        if row['attached_tool_file_name']:
            source = generate_source_key(row['attached_tool_item_id'], row['attached_tool_file_name'])
            target = generate_target_key(idx, 'attached_tool', row['attached_tool_file_name'])
            copy_to(source, target)

