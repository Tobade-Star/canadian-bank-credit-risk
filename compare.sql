-- Consolidated reported values, CAD millions. One percentage point = 100 bp.
WITH metrics AS (
    SELECT bank, year, pcl, revenue, net_income,
           100.0 * pcl / revenue AS burden
    FROM filings
), changes AS (
    SELECT bank, year, pcl, burden,
           lag(burden) OVER (PARTITION BY bank ORDER BY year) AS prior,
           pcl - lag(pcl) OVER (PARTITION BY bank ORDER BY year) AS delta
    FROM metrics
)
SELECT bank, pcl, delta, round(prior,2), round(burden,2),
       round(100 * (burden - prior)) AS change_bp
FROM changes WHERE year = 2025 ORDER BY burden DESC;
