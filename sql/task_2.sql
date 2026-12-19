-- Если установлено несколько флагов, приоритет у первого совпадения.
SELECT track,
       CASE
           WHEN finished = TRUE THEN 2
           WHEN cancelled = TRUE THEN -1
           WHEN "inDelivery" = TRUE THEN 1
           ELSE 0
       END AS status
FROM "Orders"
ORDER BY track;
