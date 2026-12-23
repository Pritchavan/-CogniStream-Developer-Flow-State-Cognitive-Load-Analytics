-- CogniStream: Developer Summary Analytics

SELECT
    developer_id,
    COUNT() AS total_sessions,
    ROUND(AVG(coding_duration), 2) AS avg_coding_minutes,
    ROUND(AVG(break_duration), 2) AS avg_break_minutes,
    ROUND(AVG(coding_percentage), 2) AS avg_coding_percentage,
    ROUND(AVG(context_switches), 2) AS avg_context_switches,
    ROUND(AVG(interruptions), 2) AS avg_interruptions,
    ROUND(AVG(total_disruptions), 2) AS avg_total_disruptions
FROM cognistream_db.developer_activity
GROUP BY developer_id
ORDER BY developer_id;