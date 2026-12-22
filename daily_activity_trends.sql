-- CogniStream: Daily Activity Trends

SELECT
    toDate(start_time) AS activity_date,
    COUNT() AS total_sessions,
    COUNT(DISTINCT developer_id) AS active_developers,
    ROUND(AVG(coding_duration), 2) AS avg_coding_minutes,
    ROUND(AVG(break_duration), 2) AS avg_break_minutes,
    ROUND(AVG(coding_percentage), 2) AS avg_coding_percentage,
    ROUND(AVG(total_disruptions), 2) AS avg_total_disruptions
FROM cognistream_db.developer_activity
GROUP BY activity_date
ORDER BY activity_date;