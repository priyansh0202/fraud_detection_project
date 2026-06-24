#calculate the total number of transactions ,total fraud,total legit and fraud percentage
select count(*) as total_transactions, 
sum(isFraud) as total_fraud,
count(*) - sum(isFraud) as total_legit, 
round(avg(isFraud)*100,2) as fraud_pct
from transactions;

#calculate the range of transaction amount and average and standard deviation of transaction amount
select round(max(TransactionAmt),2) as maximum_amt, 
round(min(TransactionAmt),2) as minimum_amt,
round(avg(TransactionAmt),2) as average_amt,
round(STDDEV(TransactionAmt),2) AS std_dev_amt
from transactions;

#calculate the range of transaction amount and average transaction amount for fraud and legit transactions
select isFraud,round(max(TransactionAmt),2) as maximum_amt, 
round(min(TransactionAmt),2) as minimum_amt,
round(avg(TransactionAmt),2) as average_amt
from transactions
group by isFraud;

