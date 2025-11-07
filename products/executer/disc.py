import pandas as pd

# CSVファイルを読み込む
input_file = './merged_copy.csv'  # 読み込むCSVファイルのパス
output_file = './merged_copy_output.csv'  # 保存するCSVファイルのパス

# CSVをDataFrameに読み込む
df = pd.read_csv(input_file)

# 'discriminator_type' 列に 'digitalcontentproductclass' を入力する
df['discriminator_type'] = 'digitalcontentproductclass'

# 結果をCSVファイルに保存する
df.to_csv(output_file, index=False)

print(f"CSVファイルに'discriminator_type'列を追加し、'{output_file}'に保存しました。")
