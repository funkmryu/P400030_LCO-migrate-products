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
          'X', # Apdx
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

with open('./_CD_1_Resume_2_SELECT_p_id_as_product_id_p_name_as_product_name__202404081106.csv') as f:
    reader = csv.DictReader(f)
    results = defaultdict(dict)
    count = 0

    # {unit_id: {'target_sku': '***', 'resume_sku': '***'}}
    for row in reader:
        item_sku = str.strip(row['item_sku'])

        if row['item_medium'] == '4':
            if item_sku[:2] == 'RX':
                results[row['unit_id']].update({'rx_resume_sku': item_sku})
            else:
                results[row['unit_id']].update({'resume_sku': item_sku})
        else:
            results[row['unit_id']].update({'target_sku': item_sku, 'target_medium': row['item_medium']})
            
        results[row['unit_id']].update({'product_id': row['product_id']})

    for key, vals in dict(results).items():
        medium_str = remove_second_character(vals['target_sku'])
        
        # 媒体文字と媒体IDが同じか
        target_symbol = vals['target_sku'][1]
        if target_symbol != symbol[int(vals['target_medium'])]:
            print('Medium Match Fail: ', key, vals)
            continue

        if medium_str == vals['resume_sku'] and 'RX' == vals['rx_resume_sku'][:2]:
            print('OK', key, vals)
        else:
            count += 1
            print('Fail', key, vals)

    print('fail: ', count)
    pprint.pprint(len(results))

