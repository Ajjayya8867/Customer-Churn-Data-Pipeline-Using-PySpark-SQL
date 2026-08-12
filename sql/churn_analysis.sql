-- Churn rate by plan
SELECT plan,
       AVG(churned) * 100 AS churn_rate_pct
FROM customer_features
GROUP BY plan
ORDER BY churn_rate_pct DESC;

-- High-risk customers
SELECT customer_id, name, plan, monthly_fee,
       usage_hours, support_tickets, risk_flag
FROM customer_features
WHERE risk_flag = 'High'
ORDER BY monthly_fee DESC;

-- Low usage customers
SELECT customer_id, name, usage_hours, churned
FROM customer_features
WHERE usage_hours < 10
ORDER BY usage_hours;
