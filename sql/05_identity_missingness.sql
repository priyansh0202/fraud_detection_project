# calculate the number of transactions with identity data and without identity data and its percentage
SELECT count(i.TransactionID) as txns_with_identity ,
count(*) - count(i.TransactionID) as missing_count,
round(count(i.TransactionID) / count(*) * 100,2) as txn_with_identity_pct ,
round((count(*) - count(i.TransactionID)) / count(*) *100,2)as missing_pct
FROM transactions t left JOIN identity i
On t.TransactionID = i.TransactionID ;

# Calculate the fraud rate for transactions with and without identity data
SELECT
CASE
	WHEN i.TransactionID is null THEN 'No identity'
    ELSE 'Has identity'
END AS group_label,    
ROUND(AVG(isFraud)*100,2) as fraud_rate
FROM transactions t LEFT JOIN identity i
ON t.TransactionID = i.TransactionID
GROUP BY group_label; 

# Calculate the fraud rate by device type
SELECT i.DeviceType ,
ROUND(AVG(isFraud)*100,2) as fraud_rate
FROM transactions t LEFT JOIN identity i
ON t.TransactionID = i.TransactionID
WHERE i.DeviceType is not null 
GROUP BY i.DeviceType;