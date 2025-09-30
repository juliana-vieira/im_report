SELECT 
    agent AS "AGENT",
    SUM(CASE WHEN category = 'ACTION' THEN 1 ELSE 0 END) as "ACTION",
    SUM(CASE WHEN category = 'TO' THEN 1 ELSE 0 END) as "TO",
    SUM(CASE WHEN category = 'RFO' THEN 1 ELSE 0 END) as "RFO",
    COUNT(*) as "TOTAL"
FROM ticket
WHERE agent NOT IN ({})
GROUP BY agent
ORDER BY "ACTION" DESC;