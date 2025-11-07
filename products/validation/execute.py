import csv
from collections import defaultdict
import pprint

symbol = [
          'D', # CD
          'J', # DVD
          'E', # DL
          'S', # ST
          '',  # Resume
          '',  # Binder
          '',  # Apdx
          '',  # Ticket
          'M', # VST
          '', # SST
          '', # MBResume
          '', # Tool
        ]

def remove_second_character(input_string):
    if len(input_string) >= 2:
        return input_string[0] + input_string[2:]
    else:
        return input_string

with open('./_ST_Resume_SELECT_p_id_as_product_id_p_name_as_product_name_u_i__202404101501.csv') as f:
    reader = csv.DictReader(f)
    results = defaultdict(dict)

    # {unit_id: {'target_sku': '***', 'resume_sku': '***'}}
    for row in reader:
        item_sku = str.strip(row['item_sku'])

        if row['item_medium'] == '4':
            results[row['unit_id']].update({'resume_sku': item_sku})
        else:
            results[row['unit_id']].update({'target_sku': item_sku, 'target_medium': row['item_medium']})
            
        results[row['unit_id']].update({'product_id': row['product_id']})
    

    for key, vals in dict(results).items():
        
        # 媒体文字と媒体IDが同じか
        medium_str = vals['target_sku'][1]
        if medium_str != symbol[int(vals['target_medium'])]:
            print('Medium Match Fail: ', key, vals)

        # レジュメSKUとターゲットSKUから媒体文字列も省略したSKUが同じか
        removed = remove_second_character(vals['target_sku'])
        if (vals['resume_sku'] != removed):
            print('Resume Match Fail', key, vals)

    pprint.pprint(results)
    pprint.pprint(len(results))
