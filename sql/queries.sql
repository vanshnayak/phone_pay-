-- Top States
SELECT state, SUM(amount) AS total_amount
FROM transactions
GROUP BY state
ORDER BY total_amount DESC
LIMIT 10;

-- Yearly Growth
SELECT year, SUM(amount) AS total
FROM transactions
GROUP BY year;

-- Payment Types
SELECT type, SUM(amount) AS total
FROM transactions
GROUP BY type;

-- State + Year Analysis
SELECT state, year, SUM(amount) AS total
FROM transactions
GROUP BY state, year;