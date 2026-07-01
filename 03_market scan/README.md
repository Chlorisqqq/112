# Market Scan - 市场扫描工具

一个用于搜索不同国家品牌市场活动的工具，支持数据采集、AI内容总结和数据导出。

## 功能特性

- 📋 数据管理 - 查看和管理采集到的市场活动数据
- 🔍 数据采集 - 自动采集社交媒体和新闻网站的品牌活动信息
- 🤖 AI总结 - 使用AI将英文内容总结成中文并进行分类
- 📤 数据导出 - 支持导出为Excel和CSV格式

## 安装步骤

1. 安装依赖：
```bash
pip install -r requirements.txt
```

2. 配置环境变量（可选）：
复制 `.env.example` 为 `.env` 并填入你的OpenAI API密钥

## 使用方法

启动应用：
```bash
streamlit run app.py
```

## 项目结构

```
.
├── app.py              # Streamlit主界面
├── config.py           # 配置文件
├── models.py           # 数据模型
├── data_store.py       # 数据存储模块
├── scraper.py          # 爬虫模块
├── ai_summarizer.py    # AI总结模块
├── requirements.txt    # 依赖列表
├── data/               # 数据存储目录
└── exports/            # 导出文件目录
```

## 支持的品牌和国家

品牌：Cabify, DiDi, DiDi Uber, inDrive, Industry, Industry Uber, Uber, Yango

国家：AR, CHL, COL, CR, DR, ECU, MX, PER

日期范围：2026年2月-6月
