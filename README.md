# Retail Intelligence Analytics Platform

A full-stack data analytics and AI-powered intelligence platform for retail businesses, built to support executive decision-making through real-time metrics, advanced SQL analytics, and LLM-generated business insights.

This project simulates a real-world retail enterprise (e.g. FMCG distributors such as Bidco-like operations) and demonstrates how a senior data analyst or analytics engineer would design, deploy, and explain an end-to-end analytics system.

---
The project demo exists at 

https://www.loom.com/share/fbbecbd457e0464bb0060c3fd0de0366




## Problem Statement

Retail companies often struggle with:
- Fragmented data across sales, inventory, and branches
- Limited visibility into product profitability and stock risks
- Static dashboards that explain *what* happened but not *why*
- Lack of executive-ready insights without manual reporting

This project addresses these gaps by combining **PostgreSQL analytics**, **interactive dashboards**, and **AI-generated insights** in a single platform.

---

## Solution Overview

The platform provides:
- Centralized retail data stored in PostgreSQL
- SQL views that model executive-level KPIs
- Interactive dashboards built with Streamlit and Plotly
- AI-generated executive summaries and forecasts using Gemini

The result is a decision-support system that moves beyond visualization into **business intelligence**.

---


---

## Dataset Design

The dataset was synthetically generated to reflect realistic retail operations and includes:

- Sales transactions
- Products and categories
- Branches and regions
- Inventory levels and stock risk indicators
- Cost, revenue, and profit relationships

All columns were designed to **correlate logically**, enabling meaningful aggregation, profitability analysis, and forecasting.

---

## Analytical SQL Views

Instead of performing analytics in Python, this project follows a **production-grade approach** by pushing logic into the database.

Key views include:

### `executive_summary`
- Total revenue
- Total profit
- Profit margin
- Number of products and branches

### `product_profitability`
- Revenue and profit by product
- Category-level performance
- Top profit contributors

### `branch_performance`
- Profit and revenue by branch
- Regional comparisons

### `inventory_risk`
- Days of stock remaining
- Low-stock and overstock indicators
- Operational risk flags

This approach improves performance, scalability, and maintainability.

---
<img width="1920" height="1080" alt="Screenshot (267)" src="https://github.com/user-attachments/assets/e699da35-876b-4ac0-adf2-f179e888b62a" />

 

## Dashboard Features

The Streamlit dashboard provides:

- Executive KPI cards (Revenue, Profit, Margin)
- Product profitability bar charts
- Branch performance comparisons
- Inventory risk tables
- Cached database queries for efficiency

The UI is designed for **non-technical stakeholders**, not analysts.


<img width="1920" height="1080" alt="Screenshot (266)" src="https://github.com/user-attachments/assets/4260b476-a670-459b-aea9-547994bcf438" />

---

## AI-Powered Insights

The platform integrates **Google Gemini (LLM)** to generate:

- Executive business summaries
- Plain-language explanations of performance
- Forward-looking revenue trend analysis
- Risk identification based on inventory and margins

The AI does not replace analytics — it **interprets** them.

This mirrors how AI is used in modern analytics teams: as an insight layer, not a decision-maker.

---

<img width="1920" height="1080" alt="Screenshot (271)" src="https://github.com/user-attachments/assets/2417d129-a439-4afa-9aed-8349b8f8a1c9" />


<img width="1920" height="1080" alt="Screenshot (269)" src="https://github.com/user-attachments/assets/28c6f655-1523-4a7d-828d-b17511316d7f" />


## Technology Stack

- **Database:** PostgreSQL
- **Backend Analytics:** SQL (Views & Aggregations)
- **Frontend:** Streamlit
- **Visualization:** Plotly
- **AI / LLM:** Google Gemini (gemini-1.0-pro)
- **Language:** Python
- **Environment Management:** `.env` variables

---

## Why This Project Stands Out

This is not a simple dashboard project.

It demonstrates:
- Strong SQL and data modeling skills
- Realistic retail business thinking
- Clean separation between data, analytics, and presentation
- Responsible and practical use of AI
- Production-style architecture suitable for real companies

This is the level of work expected from a **mid-to-senior data analyst or analytics engineer**.

---

## Future Improvements

Planned extensions include:
- Natural language → SQL querying
- Automated PDF executive reports
- Statistical anomaly detection (non-LLM)
- Role-based dashboard views
- Deployment on cloud infrastructure

---

## Author

Built by a data analyst focused on:
- Business-driven analytics
- End-to-end data systems
- Practical AI integration for decision support

