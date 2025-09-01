import json
import pandas as pd

# 读取 JSON 文件
json_file_path = '/root/autodl-tmp/output/caption/result/val_epoch.json' ##最终的测试结果输出
csv_file_path = '/root/autodl-tmp/output/caption/result/result.csv'

# 加载 JSON 数据
with open(json_file_path, 'r') as f:
    data = json.load(f)

# 将数据转换为 DataFrame
df = pd.DataFrame(data)

# 保存为 CSV 文件
df.to_csv(csv_file_path, index=False)

print(f"Converted JSON to CSV and saved to: {csv_file_path}")

import json

# 读取 JSON 文件
json_file_path = '/root/autodl-tmp/output/caption/result/val_epoch.json'

# 加载 JSON 数据
with open(json_file_path, 'r') as f:
    data = json.load(f)

# 统计以 "AI" 开头的 caption 数量
count_ai_captions = sum(1 for item in data if item['caption'].strip().lower().startswith('ai'))

print(f"Number of captions starting with 'AI': {count_ai_captions}")