-- CogniStream: Disruption Analysis

SELECT
    developer_id,
    task_category,
    COUNT() AS total_sessions,
    ROUND(AVG(context_switches), 2) AS avg_context_switches,
    ROUND(AVG(interruptions), 2) AS avg_interruptions,
    ROUND(AVG(total_disruptions), 2) AS avg_total_disruptions,
    ROUND(AVG(coding_percentage), 2) AS avg_coding_percentage
FROM cognistream_db.developer_activity
GROUP BY
    developer_id,
    task_category
ORDER BY
    avg_total_disruptions DESC;