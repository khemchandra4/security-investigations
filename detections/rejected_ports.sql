-- Note: The offline SQLite replay fixture uses start_time and end_time.
-- AWS VPC Flow Logs Parquet tables in Athena use start and "end".
SELECT
    srcaddr,
    dstaddr,
    COUNT(DISTINCT dstport) AS distinct_ports,
    COUNT(*) AS rejected_records,
    MIN(start_time) AS first_seen,
    MAX(end_time) AS last_seen
FROM vpc_flow_logs
WHERE year = '2026' AND month = '08' AND day = '13'
  AND action = 'REJECT'
GROUP BY srcaddr, dstaddr
HAVING COUNT(DISTINCT dstport) > 15
ORDER BY distinct_ports DESC, srcaddr, dstaddr;
