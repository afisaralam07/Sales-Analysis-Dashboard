# Sales Analysis Dashboard

A Streamlit-based interactive sales analysis dashboard to visualize KPIs, revenue trends, and customer insights.

---

## Overview

Sales Analysis Dashboard is a Python and Streamlit-based analytics application for business sales tracking and management. Built for interactive analysis, it offers user authentication, real-time filtering, invoice generation, and dynamic data visualizations.

---

## Features

### 🔐 User Authentication & Secure Access
Login and account creation system for admin access to dashboard functions.

### 📦 Product Management
Add new products with name, category, price, and quantity. Intuitive input forms for easy inventory handling.

### 🛒 Sales Recording
Record sales with product selection, customer details, region, channel, discounts, and order status.

### 📊 Dashboard KPIs
Real-time KPIs show monthly and all-time metrics including:
- Total Revenue
- Total Orders
- Average Discount

Includes quick customer search.

### 🏆 Top 5 Products and Customers
Data tables highlight your best-performing products and customers using revenue metrics.

### 🔍 Data Filtering
Multi-select filters for categories, channels, and regions allow granular data views.

### 📈 Interactive Visualizations
- Bar chart — Revenue by Category
- Pie chart — Revenue by Channel
- Bar chart — Revenue by Region
- Line chart — Revenue Over Time trends

### 🧾 Invoice Generation & Export
- Download sales invoices as PDF for any Order ID
- Export filtered sales data to CSV

### 🚪 Quick Logout
Secure session logout option on every page.

---

## Installation

**1. Clone the repository:**
```bash
git clone <repository-url>
```

**2. Navigate to the project folder:**
```bash
cd Sales_Analysis_Dashboard
```

**3. Create & activate a virtual environment:**

Windows:
```bash
python -m venv env
env\Scripts\activate
```

Mac/Linux:
```bash
python3 -m venv env
source env/bin/activate
```

**4. Install dependencies:**
```bash
pip install -r requirements.txt
```

---

## Usage

Run the dashboard:
```bash
streamlit run app.py
```

---

## Tech Stack

- **Python** — Backend logic
- **Streamlit** — Interactive web UI
- **Pandas** — Data processing
- **Matplotlib / Plotly** — Visualizations
- **ReportLab / FPDF** — PDF invoice generation
