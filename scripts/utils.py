import pandas as pd
from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent
CSV_PATH = ROOT_DIR / "data" / "raw" / "property_financial_data.csv"
DB_PATH = ROOT_DIR / "database" / "property_analysis.db"

def load_data(as_df=True):
    """加载数据，返回 DataFrame 或 SQLite 连接"""
    if as_df:
        return pd.read_csv(CSV_PATH)
    else:
        import sqlite3
        return sqlite3.connect(DB_PATH)

def get_business_summary(df=None):
    """按业态聚合关键指标"""
    if df is None:
        df = load_data()
    summary = df.groupby('business_type').agg({
        'project_id': 'count',
        'collection_rate': 'mean',
        'profit_margin': 'mean',
        'labor_cost_ratio': 'mean',
        'profit': 'sum'
    }).rename(columns={'project_id': 'project_count'})
    return summary.round(4)

def get_top_profit_projects(df=None, top_n=5):
    """获取利润最高的 N 个项目"""
    if df is None:
        df = load_data()
    return df.nlargest(top_n, 'profit')[['project_name', 'business_type', 'profit', 'profit_margin']]