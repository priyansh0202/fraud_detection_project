# finding 1 --

-Total transactions: 590,540
-Fraud rate: 3.50% (20,663 fraud transactions)
-Amount range: $0.25 - $31,937, mean 135$, std $239 (right skewed)

-Fraud avg : $149 vs legit avg $135 (slightly higher avg of fraud)
but fraud max: $5,191 vs legit max: $31,937 (much lower fraud max transaction)

**interpretation:**Fraudsters avoid very large transactions.

# finding 2 --

## Fraud rate by hour of day --

-Fraud rate peaks between 4 AM and 10 AM.

Hour	Fraud Rate
4       5.19%
5	    7.03%
6	    7.77%
7	    10.61%
8	    9.30%
9	    9.00%

-The highest fraud rate is at 7 AM (10.61%), which is more than 4 times the fraud rate during many afternoon hours.

Why : Legitimate users are less active during these hours.

So What : Create time-based feature


## Fraud rate by day of week  --

-Highest fraud rate: 3.72% (Day 0)
-Lowest fraud rate: 3.15% (Day 4)
-Difference: only 0.57 percentage points

Why : Fraudsters do not appear to concentrate their activity on specific days of the week.

So what : Keep day of week as a feature , but prioritize hour of day.


## Fraud rate over time (first 30 days) --

What:
Highest fraud rate:
Day 30 → 4.69%
Day 28 → 4.50%
Lowest fraud rate:
Day 25 → 1.10%
Day 24 → 1.25%
Fraud risk on Day 30 is over 4 times higher than on Day 25.

Why : Fraudsters may exploit end-of-month payment cycles.

So what :Day of month appears to be a meaningful fraud signal.
Create features 


# finding 3 --
## Fraud rate by card network --

Discover cards have higher fraud rate (7.73%) than all other card types, which cluster around 3%.

Discover- 7.73%
Mastercard-	3.43%
Visa- 3.48%
American Express- 2.87%

What:
Discover transactions have a 7.73% fraud rate.
This is more than 2× higher than Visa and Mastercard.
American Express has the lowest fraud rate among the major card networks.

Why:

Fraudsters may preferentially target Discover cards.
The dataset may contain fewer Discover transactions, making them a higher-risk segment.
Customer behavior and transaction patterns may differ by card network.

## Credit card vs Debit card fraud rate -- 

- Credit cards have more frauds (6.68%)
- Debit cards - 2.43%


## Product code patterns -- 

Product code C has the highest fraud rate (11.6%)

# finding 4 --

## Top risky email domains --

Highest fraud rate
- outlook.com - 9.46%
- hotmail.com - 5.30%
- gmail.com - 4.35%


## Is Missing R_emaildomain A Signal --

- has receiver - 8.18%
- no receiver - 2.08%

# finding 5 --

## Identity Coverage -- 

- 75.58 % transactions does not have identity data 
- 24.42% transactions have identity data

## receiver fraud rate --

- transactions with identity data - 7.85%
- transactions without identity data - 2.08%

## Device type fraud rate --

- Mobile ~10.8%, Desktop ~6.5%. Mobile 1.6x more frauded



# finding 6 --

Product code C + credit - 16.92%
Product code C + debit - 8.16%

- Product code C combinations have higher fraud risk
 
