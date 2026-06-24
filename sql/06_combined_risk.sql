# calculate the top 10 most risky combinations of  product code and card type
SELECT ProductCD , card6, 
ROUND(AVG(isFraud)*100,2) as fraud_rate
FROM transactions 
GROUP BY ProductCD,card6
HAVING COUNT(*) >= 1000
ORDER BY fraud_rate DESC
LIMIT 10;