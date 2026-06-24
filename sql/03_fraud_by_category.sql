#calucate the fraud rate by card network
SELECT card4,
ROUND(AVG(isFraud)*100,2) as fraud_rate
FROM transactions
where card4 is not null
GROUP BY card4;

#Calculate the fraud rate by Card type - credit or debit
select card6,
round(avg(isFraud)*100,2) as fraud_rate
from transactions
where card6 is not null
group by card6;

#Calculate the fraud rate by Product code
SELECT ProductCD,
ROUND(AVG(isFraud)*100,2) as fraud_rate
FROM transactions
GROUP BY ProductCD
ORDER BY fraud_rate DESC;