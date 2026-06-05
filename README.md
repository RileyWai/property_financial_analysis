# 物业项目经营健康度与盈利能力分析

> 模拟某物业管理公司的财务数据，从海量数据中提取洞察，辅助管理层决策。

## 背景与业务问题
物业行业普遍“增收入不增利润”，净利率已跌破5%。通过分析30个在管项目的收缴率、成本结构、利润率，定位亏损项目并给出优化建议。

## 数据来源
基于行业真实KPI（收缴率85-95%，人工成本占比53-60%等）模拟生成，非真实企业数据，但指标逻辑完全参照物业管理财务特征。

## 核心结论（截图见property_financial_analysis\reports\figures\property_analysis.png）
2. 核心分析结论（自动输出）
## 1. 平均收缴率: 90.0%
## 2. 平均净利率: 36.7%
## 3. 人工成本占营收比重: 38.4%
## 4. 增值收入占总收入比重: 13.2%
## 5. TOP5 项目利润占比: 33.2%
## 6. 亏损项目数量: 0 个
## 如何运行
```bash
### 方式一：一键全流程（推荐）
```bash
python scripts/run_all.py

### 方式二：分步执行
# 1. 生成模拟数据
python scripts/data_generator.py

# 2. 运行可视化（生成图片+终端结论）
python scripts/visualization.py

# 3. 启动交互式看板（需先安装 streamlit）
streamlit run dashboard/app.py

###方式三：直接查看 SQL 分析
# 在 VS Code 中安装 SQLite 插件，打开 database/property_analysis.db，执行 scripts/sql_queries.sql 中的查询。
