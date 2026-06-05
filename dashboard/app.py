import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import sys
from pathlib import Path

# 将项目根目录加入 path，以便导入 utils
ROOT_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT_DIR))
from scripts.utils import load_data, get_business_summary

st.set_page_config(page_title="物业项目经营看板", layout="wide")
st.title("🏢 某物业项目经营健康度看板")

# 加载数据
df = load_data()

# 侧边栏筛选
st.sidebar.header("筛选条件")
selected_business = st.sidebar.multiselect(
    "选择业态", 
    options=df['business_type'].unique(),
    default=df['business_type'].unique()
)
min_collection = st.sidebar.slider("最低收缴率", 0.7, 1.0, 0.8)

filtered_df = df[
    (df['business_type'].isin(selected_business)) & 
    (df['collection_rate'] >= min_collection)
]

# 显示关键指标
col1, col2, col3, col4 = st.columns(4)
col1.metric("项目总数", len(filtered_df))
col2.metric("平均收缴率", f"{filtered_df['collection_rate'].mean():.1%}")
col3.metric("平均净利率", f"{filtered_df['profit_margin'].mean():.1%}")
col4.metric("总利润", f"{filtered_df['profit'].sum():,.0f} 元")

# 两个图表
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("收缴率 vs 净利率")
    fig, ax = plt.subplots()
    ax.scatter(filtered_df['collection_rate'], filtered_df['profit_margin']*100, alpha=0.6)
    ax.axvline(0.9, color='r', linestyle='--', label='收缴率警戒线')
    ax.set_xlabel("收缴率")
    ax.set_ylabel("净利率 (%)")
    ax.legend()
    st.pyplot(fig)

with col_right:
    st.subheader("各业态平均净利率")
    biz_summary = get_business_summary(filtered_df)
    st.bar_chart(biz_summary['profit_margin'] * 100)

# 显示原始数据表格
st.subheader("项目明细数据")
st.dataframe(filtered_df)

# 在终端运行：streamlit run dashboard/app.py