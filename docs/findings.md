## finding 1 -- 

-Total transactions: 590,540
-Fraud rate: 3.50% (20,663 fraud transactions)
-Amount range: $0.25 - $31,937, mean 135$, std $239 (right skewed)

-Fraud avg : $149 vs legit avg $135 (slightly higher avg of fraud)
but fraud max: $5,191 vs legit max: $31,937 (much lower fraud max transaction)

**interpretation:**Fraudsters avoid very large transactions.


## finding 2.1 -- Fraud rate peaks between 5 AM and 10 AM.

-Fraud rate peaks between 5 AM and 10 AM.

Hour	Fraud Rate
5	    7.03%
6	    7.77%
7	    10.61%
8	    9.30%
9	    9.00%

-The highest fraud rate is at 7 AM (10.61%), which is more than 4 times the fraud rate during many afternoon hours.

Why : Legitimate users are less active during these hours.

So What : Create time-based feature


## finding 2.2 --

-Highest fraud rate: 3.72% (Day 0)
-Lowest fraud rate: 3.15% (Day 4)
-Difference: only 0.57 percentage points

Why : Fraudsters do not appear to concentrate their activity on specific days of the week.

So what : Keep day of week as a feature , but prioritize hour of day.


## finding 2.3 --

What:
Highest fraud rate:
Day 30 → 4.69%
Day 28 → 4.50%
Lowest fraud rate:
Day 25 → 1.10%
Day 24 → 1.25%
Fraud risk on Day 30 is over 4 times higher than on Day 25.

Why : 

Fraudsters may exploit end-of-month payment cycles.


## finding 3 --

Discover cards have a dramatically higher fraud rate (7.73%) than all other card types, which cluster around 3%.

Discover- 7.73%
Mastercard-	3.43%
Visa- 3.48%
American Express- 2.87%

What:
Discover transactions have a 7.73% fraud rate.
This is more than 2× higher than Visa and Mastercard.
American Express has the lowest fraud rate among the major card networks.

Why:

Possible reasons:

Fraudsters may preferentially target Discover cards.
The dataset may contain fewer Discover transactions, making them a higher-risk segment.
Customer behavior and transaction patterns may differ by card network.

## finding 4 --

## finding 5 --

## finding 6 --
 
