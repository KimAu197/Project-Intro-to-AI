import os
import shutil
import json
import random
import shutil
from datetime import datetime

def copy_images(source_folder, destination_folder):
    # 确保目标文件夹存在
    os.makedirs(destination_folder, exist_ok=True)

    # 遍历源文件夹中的所有文件
    for filename in os.listdir(source_folder):
        # 检查文件扩展名是否为图片格式
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
            # 构建源文件和目标文件的完整路径
            source_file = os.path.join(source_folder, filename)
            destination_file = os.path.join(destination_folder, filename)
            # 复制文件
            shutil.copy2(source_file, destination_file)
            print(f'复制: {source_file} 到 {destination_file}')

##使用示例

destination_folder = '/root/autodl-tmp/data/all_p/Images'   # 源文件夹路径
source_folder =  '/root/autodl-tmp/data/train/selected_images'# 目标文件夹路径
copy_images(source_folder, destination_folder)


# 输入和输出文件路径
input_file = '/root/autodl-tmp/data/all_p/caption_all.json'
output_file = '/root/autodl-tmp/data/all_p/train.json'

# 读取原始 JSON 文件
with open(input_file, 'r') as f:
    data = json.load(f)

# 创建一个新的字典以存储 COCO 格式的数据
coco_format_data = []

# 使用字典来存储每个图像的 caption
image_captions = {}

# 遍历原始数据
for entry in data:
    # 替换路径中的反斜杠为正斜杠
    image_path = entry['image'].replace('\\', '/')
    caption = entry['caption']
    
    # 如果图像路径不在字典中，初始化一个列表
    if image_path not in image_captions:
        image_captions[image_path] = []
    
    # 将 caption 添加到对应图像的列表中
    image_captions[image_path].append(caption)

# 将合并后的数据转换为 COCO 格式
for img_id, (image, captions) in enumerate(image_captions.items()):
    coco_format_data.append({
        'image_id': img_id,
        'image': image,
        'caption': captions[0]  
    })

# 将结果写入新的 JSON 文件
with open(output_file, 'w') as f:
    json.dump(coco_format_data, f, indent=4)

print(f"转换完成，已保存为 {output_file}")


random.seed(42)  

# 备份原始文件
original_file = '/root/autodl-tmp/data/all_p/train.json'
backup_file = f'{original_file}.backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}'
shutil.copy2(original_file, backup_file)


with open(original_file, 'r') as f:
    data = json.load(f)

# 随机打乱顺序
random.shuffle(data)

# 重新分配 image_id
for i, item in enumerate(data):
    item['image_id'] = i

with open(original_file, 'w') as f:
    json.dump(data, f, indent=4)

print(f"Original file backed up to: {backup_file}")
print(f"Data has been shuffled and saved to: {original_file}")
print(f"Total number of entries: {len(data)}")

# 打印前几个条目作为验证
print("\nFirst 5 entries after shuffling:")
for i in range(5):
    print(f"ID: {data[i]['image_id']}, Image: {data[i]['image']}")