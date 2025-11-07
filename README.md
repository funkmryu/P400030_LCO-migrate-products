## 投入フロー
### 1.媒体ごとのバターン表の生成
```bash
python3 executer/patterns.py
```
### 2.元データの生成
```bash
python3 executer/originals.py
```
### 3.デジコン抽出
```bash
python3 executer/extract.py
```
### 4.デジコンのコンパイル（データ整形）
```bash
python3 executer/compile.py
```
### 5.マッピング
中間テーブルデータの生成
```bash
python3 executer/mapping.py
```
### 6.DBへの投入
事前にサーバーとDB情報を適切な環境に変更しておく
```bash
python3 executer/bulk_ssh.py
```
