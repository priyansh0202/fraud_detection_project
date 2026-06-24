#calcluate the total number of transactions ,total fraud and fraud rate by hour of day
select floor((TransactionDT % 86400)/3600) as hour_of_day,
count(*) as total_transactions,
sum(isFraud) as fraud_count,
round(avg(isFraud)*100,2) as fraud_rate
from transactions 
group by hour_of_day 
order by hour_of_day ;

#Calculate the fraud rate by day of week
select floor((TransactionDT / 86400) % 7) as Day_of_week,
count(*) as total_transactions,
sum(isFraud) as fraud_count,
round(avg(isFraud)*100,2) as fraud_rate
from transactions 
group by Day_of_week 
order by Day_of_week ;

#Calculate the fraud rate by days
select floor(TransactionDT / 86400) as days,
count(*) as total_transactions,
sum(isFraud) as fraud_count,
round(avg(isFraud)*100,2) as fraud_rate
from transactions 
group by days 
order by days limit 30;

