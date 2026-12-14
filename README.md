# learn_python
一句话简介：238 天从 0 学 Python → 向量库 / RAG 方向的每日练习仓库
## 环境与运行
- Python 3.14.6（Anaconda）
- 依赖：requests / jieba / numpy
- 安装：pip install -r requirements.txt
- 跑阶段1验收脚本：python day39.py（拉三城天气 → day39_board.json）
- 跑盲写脚本：python day40_blind.py（→ day40_blind.json）
## 文件说明
- dayN.py：每天正课脚本
- dayN_blind.py / dayN_blind.json：盲写热身脚本与产物
- 各类 day*_*.json：倒排索引、TF-IDF、BM25、NumPy 练习、天气看板
- 从0学习Python笔记.docx：三栏（报错原文 / 原因 / 解决）笔记
## 示例产物
day39_board.json 的 5 个顶层键：
- 城市数: int
- 各城温度: {城市: 温度}
- 统计: {最高: [城市,温度], 最低: [城市,温度], 均值: float}
- 降序排名: [[城市,温度],...]
- 跳过数: int
## 进度
Day1–40（2026/11/5 起），阶段 1 · Python 进阶收官；阶段 2 向量与嵌入 12/17 起
