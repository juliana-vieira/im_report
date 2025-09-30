WITH total_categories AS (
    SELECT 
        SUM(CASE WHEN category = 'ACTION' THEN 1 ELSE 0 END) as total_action,
        SUM(CASE WHEN category = 'TO' THEN 1 ELSE 0 END) as total_to,
        SUM(CASE WHEN category = 'RFO' THEN 1 ELSE 0 END) as total_rfo
    FROM ticket
    WHERE agent NOT IN ({})
),
agents_input AS (
    SELECT ? as total_agents 
)
SELECT 
    ROUND((total_action * 1.0 / total_agents), 2) as "ACTION",
    ROUND((total_to * 1.0 / total_agents), 2) as "TO",
    ROUND((total_rfo * 1.0 / total_agents), 2) as "RFO"
FROM total_categories, agents_input;