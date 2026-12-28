# E-commerce data analysis dashboard

**Live dashboard:** (https://commerce-data-analysis-dashboard-4mpzat8nfu3ufegfjbp6ow.streamlit.app/)

I took a messy file of 12,500 e-commerce orders, cleaned it with pandas, and built a Streamlit dashboard to show where the revenue comes from and how much is lost to returns. You can filter everything by region, category and sales channel.

## What I found

- **Standing desks earn the most.** They make up 4.3% of orders but 17.6% of revenue.
- **Online is the biggest channel**, with 46.5% of revenue. Retail stores come second with 26.6%.
- **VIP customers don't spend more per order.** They average $139.93, compared with $143.15 for returning customers and $140.88 for new ones.
- **8.1% of orders were returned.** Taking them out drops revenue from $1,756,117 to $1,620,532.

Revenue is after discounts. The average order is $142.20.

## How I cleaned the data

| Problem | What I did |
|---|---|
| 150 exact duplicate rows | Removed them, leaving 12,350 orders |
| Mixed capitals, such as `ELECTRONICS` and `electronics` | Put them into one format |
| Prices stored as text, some with a `$` | Removed the symbol and converted them to numbers |
| Missing category, region, customer type or shipping method | Marked as "Unknown" so the orders still count in the totals |
| About 75% of order dates unreadable (`########`) | Left dates out of the analysis |

The dates that survived only cover days 1 to 9 of January to September. A monthly chart would have looked fine and been wrong, so there isn't one.

## Limits

- About half of the customers appear under more than one customer type, for example both New and Returning. The customer type results describe orders, not people.
- With no reliable dates, I can't say anything about growth or seasonality.

## Data

A sample ecommerce sales dataset of 12,500 orders, used for practice.

## Files

- `Python.ipynb`: cleaning and analysis
- `ecommerce_raw.csv`: original data
- `ecommerce_clean.csv`: cleaned data used by the dashboard
- `app.py`: dashboard code
- `requirements.txt`: libraries needed

## Run it yourself

```
pip install -r requirements.txt
python -m streamlit run app.py
```

Built with Python, pandas, Plotly and Streamlit.
