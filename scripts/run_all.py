import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent

def run_script(script_rel_path):
    script_path = ROOT_DIR / script_rel_path
    print(f"\n🚀 运行 {script_path} ...")
    result = subprocess.run([sys.executable, str(script_path)], capture_output=False)
    if result.returncode != 0:
        print(f"❌ 运行失败: {script_path}")
        sys.exit(1)
    else:
        print(f"✅ 完成 {script_path}")

if __name__ == "__main__":
    print("="*50)
    print("开始执行全流程分析")
    print("="*50)
    
    # 1. 生成数据
    run_script("scripts/data_generator.py")
    
    # 2. 运行可视化（生成图表和终端结论）
    run_script("scripts/visualization.py")
    
    # 3. 可选：打印 SQL 查询结果（需要 sqlite3）
    print("\n📋 SQL 查询示例结果（收缴率<90%的项目）")
    import sqlite3
    db_path = ROOT_DIR / "database" / "property_analysis.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.execute("SELECT project_name, collection_rate FROM project_financial WHERE collection_rate < 0.9 LIMIT 5;")
    for row in cursor:
        print(f"  {row[0]}: {row[1]:.1%}")
    conn.close()
    
    print("\n✨ 全流程执行完毕！")
    print("   - 查看图表: reports/figures/property_analysis.png")
    print("   - 运行看板: streamlit run dashboard/app.py")