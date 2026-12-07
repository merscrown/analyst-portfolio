-- 1. Funnel by step and conversion from the first step
WITH steps AS (
    SELECT event_type, COUNT(DISTINCT user_id) AS users
    FROM events GROUP BY event_type
)
SELECT event_type,
       users,
       ROUND(100.0 * users / FIRST_VALUE(users) OVER (ORDER BY CASE event_type
            WHEN 'visit' THEN 1 WHEN 'add_to_cart' THEN 2
            WHEN 'checkout' THEN 3 ELSE 4 END), 1) AS pct_from_visit
FROM steps
ORDER BY CASE event_type WHEN 'visit' THEN 1 WHEN 'add_to_cart' THEN 2
                         WHEN 'checkout' THEN 3 ELSE 4 END;

-- 2. Purchase conversion by acquisition channel
SELECT u.channel,
       COUNT(DISTINCT u.user_id) AS users,
       COUNT(DISTINCT CASE WHEN e.event_type = 'purchase' THEN u.user_id END) AS buyers,
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN e.event_type = 'purchase' THEN u.user_id END)
             / COUNT(DISTINCT u.user_id), 2) AS cr_pct
FROM users u LEFT JOIN events e USING (user_id)
GROUP BY u.channel ORDER BY cr_pct DESC;

-- 3. Cohort retention: share of users who ordered N months after signup
WITH cohort AS (
    SELECT user_id, STRFTIME('%Y-%m', signup_date) AS cohort_month, signup_date FROM users
),
activity AS (
    SELECT c.cohort_month,
           c.user_id,
           (CAST(STRFTIME('%Y', o.order_date) AS INT) - CAST(STRFTIME('%Y', c.signup_date) AS INT)) * 12
           + CAST(STRFTIME('%m', o.order_date) AS INT) - CAST(STRFTIME('%m', c.signup_date) AS INT) AS month_n
    FROM cohort c JOIN orders o USING (user_id)
),
sizes AS (SELECT cohort_month, COUNT(*) AS size FROM cohort GROUP BY cohort_month)
SELECT a.cohort_month, s.size, a.month_n,
       ROUND(100.0 * COUNT(DISTINCT a.user_id) / s.size, 1) AS retention_pct
FROM activity a JOIN sizes s USING (cohort_month)
WHERE a.month_n BETWEEN 0 AND 3
GROUP BY a.cohort_month, a.month_n ORDER BY a.cohort_month, a.month_n;

-- 4. Revenue and LTV per user by channel
SELECT u.channel,
       COUNT(DISTINCT u.user_id) AS users,
       ROUND(SUM(o.amount), 0) AS revenue,
       ROUND(SUM(o.amount) / COUNT(DISTINCT u.user_id), 1) AS ltv_per_user
FROM users u LEFT JOIN orders o USING (user_id)
GROUP BY u.channel ORDER BY ltv_per_user DESC;
