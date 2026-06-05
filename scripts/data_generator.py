import pandas as pd
import numpy as np
import random
import os
import sqlite3
from pathlib import Path

# 设置随机种子保证可复现
np.random.seed(42)
random.seed(42)

# 获取项目根目录（假设此脚本位于 scripts/ 下）
ROOT_DIR = Path(__file__).parent.parent
DATA_RAW_DIR = ROOT_DIR / "data" / "raw"
DATABASE_DIR = ROOT_DIR / "database"

# 创建目录
DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

# 项目名称与业态映射（参考华保盛服务类型）
project_names = [
    '青秀区政府大院', '五象新区产业园', '广西大学', '医科大附属医院', '绿地中央广场',
    '南宁东站', '民族广场', '高新区管委会', '滨江公馆', '五象养老中心',
    '江南区政府', '柳州产业园', '桂林电子科大', '区人民医院', '万达华府',
    '火车东站', '朝阳广场', '经开区管委会', '江湾公馆', '青秀养老院'
]

business_types = [
    '党政机关', '产业园区', '学校', '医院', '高档住宅',
    '交通枢纽', '市政广场', '事业单位', '高端住宅', '养老机构'
]

# 不同业态的每平米基础成本与收入（元/平米/月）
cost_per_sqm_base = {
    '党政机关': 5.2, '产业园区': 4.8, '学校': 4.5, '医院': 6.8, '高档住宅': 3.2,
    '交通枢纽': 7.5, '市政广场': 4.2, '事业单位': 5.0, '高端住宅': 3.5, '养老机构': 6.0
}
revenue_per_sqm_base = {
    '党政机关': 8.5, '产业园区': 7.8, '学校': 6.5, '医院': 12.0, '高档住宅': 4.5,
    '交通枢纽': 13.0, '市政广场': 6.0, '事业单位': 7.5, '高端住宅': 5.0, '养老机构': 9.0
}

projects = []

for i in range(30):
    biz_type = np.random.choice(business_types)
    area = np.random.randint(50000, 150000)          # 管理面积 5万-15万平米
    price_per_sqm = revenue_per_sqm_base[biz_type] * np.random.uniform(0.9, 1.1)
    saturated_revenue = area * price_per_sqm        # 饱和应收物业费（元/月）

    # 关键经营指标
    collection_rate = np.random.uniform(0.82, 0.98)   # 收缴率 82%-98%
    actual_revenue = saturated_revenue * collection_rate

    # 成本
    cost_per_sqm = cost_per_sqm_base[biz_type] * np.random.uniform(0.9, 1.15)
    total_cost = area * cost_per_sqm
    labor_cost_ratio = np.random.uniform(0.48, 0.60)  # 人工成本占比 48%-60%
    labor_cost = total_cost * labor_cost_ratio

    # 增值服务收入（社区团购、家政等）
    value_added_ratio = np.random.uniform(0.05, 0.25)
    value_added_revenue = actual_revenue * value_added_ratio

    # 利润及利润率
    profit = actual_revenue + value_added_revenue - total_cost
    profit_margin = profit / (actual_revenue + value_added_revenue) if (actual_revenue + value_added_revenue) > 0 else 0

    projects.append({
        'project_id': f'P_{i+1:03d}',
        'project_name': random.choice(project_names),
        'business_type': biz_type,
        'area_sqm': area,
        'avg_price_per_sqm': round(price_per_sqm, 2),
        'saturated_revenue': round(saturated_revenue, 2),
        'collection_rate': round(collection_rate, 4),
        'actual_revenue': round(actual_revenue, 2),
        'value_added_revenue': round(value_added_revenue, 2),
        'total_cost': round(total_cost, 2),
        'labor_cost': round(labor_cost, 2),
        'labor_cost_ratio': round(labor_cost_ratio, 4),
        'profit': round(profit, 2),
        'profit_margin': round(profit_margin, 4),
        'customer_satisfaction': round(np.random.uniform(65, 98), 1)
    })

df = pd.DataFrame(projects)

# 保存为 CSV
csv_path = DATA_RAW_DIR / "property_financial_data.csv"
df.to_csv(csv_path, index=False, encoding='utf-8-sig')
print(f"✅ CSV 已保存至: {csv_path}")

# 保存为 SQLite 数据库
db_path = DATABASE_DIR / "property_analysis.db"
conn = sqlite3.connect(db_path)
df.to_sql('project_financial', conn, if_exists='replace', index=False)
conn.close()
print(f"✅ SQLite 数据库已保存至: {db_path}")

print("\n数据预览：")
print(df.head())