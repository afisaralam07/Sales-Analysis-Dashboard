# Sales Analysis Dashboard

## Overview
Sales Analysis Dashboard is a Python and Streamlit-based analytics application for business sales tracking and management. Built for interactive analysis, it offers user authentication, real-time filtering, invoice generation, and dynamic data visualizations.

## Features

**User Authentication & Secure Access**  
  Login and account creation system for admin access to dashboard functions.


**Product Management**  
  Add new products with name, category, price, and quantity. Intuitive input forms for easy inventory handling.


**Sales Recording**  
  Record sales with product selection, customer details, region, channel, discounts, and order status. 



**Dashboard KPIs**  
  Real-time KPIs show monthly and all-time metrics including Total Revenue, Total Orders, and Average Discount. Includes quick customer search.


**Top 5 Products and Customers**  
  Data tables highlight your best-performing products and customers using revenue metrics.

**Data Filtering**  
  Multi-select filters for categories, channels, and regions allow granular data views.

**Interactive Visualizations**  
   Bar chart for Revenue by Category
   Pie chart for Revenue by Channel
   Pie chart for Revenue by Channel
   Bar chart for Revenue by Region
   Line chart for Revenue Over Time trends

**Invoice Generation & Export**  
Download sales invoices as PDF for any order ID and export filtered sales data to CSV.

 

**Quick Logout**  
  Secure session logout option on every page.

## Installation

1. Clone the repository:
    ```
    git clone <>
    ```
2. Navigate to the project folder:
    ```
    cd Sales_Analysis_Dashboard
    ```
3. Create & activate a virtual environment:
    Windows:
        python -m venv env
        env\Scripts\activate
    Mac/Linux:
        python3 -m venv env
        source env/bin/activate
4. Install dependencies:
    pip install -r requirements.txt
## Usage

Run the dashboard: streamlit run app.py
