import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# 设置中文显示（避免乱码）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'WenQuanYi Micro Hei']
plt.rcParams['axes.unicode_minus'] = False

# 路径
ROOT_DIR = Path(__file__).parent.parent
CSV_PATH = ROOT_DIR / "data" / "raw" / "property_financial_data.csv"
FIG_DIR = ROOT_DIR / "reports" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# 读取数据
df = pd.read_csv(CSV_PATH)

# 创建图表
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. 收缴率 vs 利润率散点图（带警戒线）
scatter = axes[0, 0].scatter(df['collection_rate'], df['profit_margin'] * 100, 
                             c=df['profit'], cmap='RdYlGn', alpha=0.7, s=80)
axes[0, 0].axvline(0.9, color='red', linestyle='--', linewidth=1.5, label='收缴率警戒线 (90%)')
axes[0, 0].axhline(0, color='gray', linestyle='-', linewidth=0.8)
axes[0, 0].set_xlabel('物业费收缴率')
axes[0, 0].set_ylabel('净利率 (%)')
axes[0, 0].set_title('各项目经营健康度分布 (颜色代表利润额)')
axes[0, 0].legend()
plt.colorbar(scatter, ax=axes[0, 0], label='利润额 (元)')

# 2. 成本结构条形图（平均人工成本 vs 其他成本）
avg_labor = df['labor_cost'].mean()
avg_other = (df['total_cost'] - df['labor_cost']).mean()
axes[0, 1].bar(['人工成本', '其他成本'], [avg_labor, avg_other], color=['#ff7f0e', '#1f77b4'])
axes[0, 1].set_title('平均成本结构分析')
axes[0, 1].set_ylabel('金额 (元)')
for i, v in enumerate([avg_labor, avg_other]):
    axes[0, 1].text(i, v + 0.02 * max(avg_labor, avg_other), f'{v:,.0f}', ha='center')

# 3. 各业态盈利能力对比（按利润率排序）
biz_summary = df.groupby('business_type')[['profit_margin', 'collection_rate']].mean().sort_values('profit_margin')
biz_summary['profit_margin_pct'] = biz_summary['profit_margin'] * 100
biz_summary['profit_margin_pct'].plot(kind='barh', ax=axes[1, 0], color='teal')
axes[1, 0].set_xlabel('平均净利率 (%)')
axes[1, 0].set_title('不同业态平均净利率对比')

# 4. 利润集中度饼图（TOP5 vs 其余）
top5_profit = df.nlargest(5, 'profit')['profit'].sum()
other_profit = df['profit'].sum() - top5_profit
axes[1, 1].pie([top5_profit, other_profit], 
               labels=[f'TOP5项目\n利润贡献', '其余项目'], 
               autopct='%1.1f%%', startangle=90, colors=['#2ca02c', '#d62728'])
axes[1, 1].set_title('利润集中度分析')

plt.tight_layout()
plt.savefig(FIG_DIR / 'property_analysis.png', dpi=150, bbox_inches='tight')
plt.show()

print(f"✅ 图表已保存至: {FIG_DIR / 'property_analysis.png'}")

# 打印关键数值结论
print("\n" + "="*50)
print("📊 核心分析结论")
print("="*50)
print(f"1. 平均收缴率: {df['collection_rate'].mean():.1%}")
print(f"2. 平均净利率: {df['profit_margin'].mean():.1%}")
print(f"3. 人工成本占营收比重: {df['labor_cost'].sum() / df['actual_revenue'].sum():.1%}")
total_revenue = df['actual_revenue'].sum() + df['value_added_revenue'].sum()
print(f"4. 增值收入占总收入比重: {df['value_added_revenue'].sum() / total_revenue:.1%}")
print(f"5. TOP5 项目利润占比: {(top5_profit / df['profit'].sum()):.1%}")
print(f"6. 亏损项目数量: {(df['profit'] < 0).sum()} 个")