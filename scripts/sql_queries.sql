-- 1. 找出收缴率低于 90% 的问题项目
SELECT project_name, business_type, collection_rate, actual_revenue, profit
FROM project_financial 
WHERE collection_rate < 0.90 
ORDER BY collection_rate;

-- 2. 按业态统计关键指标（使用 CTE）
WITH summary AS (
    SELECT 
        business_type,
        COUNT(*) as project_count,
        AVG(collection_rate) as avg_collection_rate,
        AVG(profit_margin) as avg_profit_margin,
        AVG(labor_cost_ratio) as avg_labor_cost_ratio,
        SUM(profit) as total_profit
    FROM project_financial
    GROUP BY business_type
)
SELECT * FROM summary ORDER BY total_profit DESC;

-- 3. 利润率低于 5% 的亏损或微利项目（行业警戒线）
SELECT project_name, business_type, profit_margin, profit
FROM project_financial
WHERE profit_margin < 0.05
ORDER BY profit_margin;

-- 4. 人工成本占比超过 55% 且利润率低于 0 的项目
SELECT project_name, business_type, labor_cost_ratio, profit_margin
FROM project_financial
WHERE labor_cost_ratio > 0.55 AND profit_margin < 0;

-- 5. 各业态增值服务收入占比与利润率关系
SELECT 
    business_type,
    AVG(value_added_revenue / (actual_revenue + value_added_revenue)) as avg_value_added_ratio,
    AVG(profit_margin) as avg_profit_margin
FROM project_financial
GROUP BY business_type;