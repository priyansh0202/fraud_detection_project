#Calculate the top 15 most risky email domains
SELECT P_emaildomain,
ROUND(AVG(isFraud)*100,2) as fraud_rate
FROM transactions
GROUP BY P_emaildomain
HAVING COUNT(*) >= 1000
ORDER BY fraud_rate DESC 
LIMIT 15;

#calculate the fraud rate for transactions with and without reciever email domain
SELECT 
CASE 
	WHEN R_emaildomain IS NULL OR R_emaildomain = '' THEN 'No receiver'
	ELSE 'Has receiver'
END AS status, 
ROUND(AVG(isFraud)*100,2) as fraud_rate,
COUNT(*) AS total_transactions,
SUM(isFraud) AS fraud_count  
FROM transactions
GROUP BY status;