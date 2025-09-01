# <center> Backdoor attacks in image captioning tasks: Vulnerability assessment and defense strategy </center>

<center> 罗金子 21300180123 数学与应用数学 </center>

## 具体代码

### 1. 数据集

- 数据集为 [Flickr8k](https://shannon.cs.illinois.edu/DenotationGraph/data/index.html) 数据集，其中包含 8,000 张图片和对应的 5 个描述

### 2. 模型

- 模型为 [BLIP: Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation](https://arxiv.org/abs/2201.12086) 中的模型，具体代码在 [BLIP](https://github.com/salesforce/BLIP)
- 根据需要调整configs文件已经data存储位置

### 3. 处理数据

- 处理数据代码在 code/attack/poison.ipynb 文件中，包括选择数据，拆分数据集，生成中毒图片和有毒标签
- 处理caption格式代码在 code/attack/change.py 文件中，包括将caption格式转化为```json {"id":0, image:"XXX.png", "caption":"XXX"}```格式

### 4. 攻击与防御

- 训练攻击的代码直接调用 BLIP 的训练代码train_caption.py，在 BLIP 的项目文件夹中运行
- 训练防御的代码在 code/defense/defense.py 文件中
- 将防御文件放在blip项目的文件夹内再运行

### 5. 评估

- 一个省力的验证中毒数据的文件，放在eval/test.py文件中


### 6. 结果示例

- 放在result文件夹里了 里面有示例的测试数据集 以及最终的结果