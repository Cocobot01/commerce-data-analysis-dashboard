# E-commerce sales analysis

I cleaned a messy file of 12,500 e-commerce orders in Python, answered a set of business questions, and built a dashboard to explore the results.

## Files

- `Python.ipynb`: data cleaning and analysis
- `ecommerce_raw.csv`: the original data
- `ecommerce_clean.csv`: the cleaned data, created by the notebook
- `app.py`: the Streamlit dashboard

[add: where the data came from, and whether it is synthetic]

## Cleaning

- Removed 150 exact duplicate rows, leaving 12,350 orders.
- Fixed inconsistent capitals in category, region and customer type.
- Removed dollar signs from prices and converted them to numbers.
- Marked missing categories, regions, customer types and shipping methods as "Unknown" so those orders still count in the totals.
- Left out the order dates. About 75% were unreadable (`########`), and the ones that survived only covered days 1 to 9 of January to September, so a monthly trend would have been misleading.

## Findings

- Total revenue is $1,756,117 after discounts, with an average order of $142.20.
- Standing desks bring in 17.6% of revenue from 4.3% of orders.
- Online is the biggest channel, with 46.5% of revenue.
- VIP customers don't spend more per order. Their average is $139.93, against $143.15 for returning customers and $140.88 for new ones.
- 8.1% of orders were returned. Without them, revenue drops to $1,620,532.

## Limits

About half of the customers appear under more than one customer type, so that split describes orders better than it describes people.

## Run it

```
pip install -r requirements.txt
python -m streamlit run app.py
```
