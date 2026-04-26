# E-Commerce Sales Dashboard

Analyzes 100k+ orders from the Olist Brazilian e-commerce dataset.
Built with Python, SQLite, and Streamlit.

## What it shows

- Monthly revenue trend
- Top 10 product categories by revenue
- Payment method breakdown
- Revenue by customer state

## Tech stack

Python · pandas · SQLite · Plotly · Streamlit

## How to run

```bash
pip install -r requirements.txt
python load_data.py   # run once to build DB
streamlit run app.py  # launch dashboard
```

## 📸 Dashboard Preview

<p align="center">
  <img src="screenshots/revenue_trends.png" width="32%"/>
  <img src="screenshots/categories_payment_types.png" width="32%"/>
  <img src="screenshots/monthly_revenue.png" width="32%"/>
</p>
