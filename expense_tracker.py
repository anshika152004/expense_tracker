import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="Personal Expense Tracker", page_icon="💸")

FILE_PATH = 'expenses.csv'

# Load or create expenses file
if os.path.exists(FILE_PATH) and os.path.getsize(FILE_PATH) > 0:
    expenses = pd.read_csv(FILE_PATH)
else:
    expenses = pd.DataFrame(columns=['Date', 'Category', 'Description', 'Amount'])


st.title('💰 Personal Expense Tracker')

# Input form
st.header('Add a New Expense')
date = st.date_input("Date")
category = st.selectbox("Category", ['Food', 'Transport', 'Bills', 'Shopping', 'Entertainment', 'Others'])
description = st.text_input("Description")
amount = st.number_input("Amount (INR)", min_value=0.0, format="%.2f")

if st.button("Add Expense"):
    new_data = {"Date": date, "Category": category, "Description": description, "Amount": amount}
    expenses = pd.concat([expenses, pd.DataFrame([new_data])], ignore_index=True)
    expenses.to_csv(FILE_PATH, index=False)
    st.success("Expense added successfully!")

st.header("📑 Expense History")
st.dataframe(expenses)
st.header("📊 Expense Distribution by Category")

if not expenses.empty:
    category_summary = expenses.groupby("Category")["Amount"].sum()
    fig, ax = plt.subplots()
    ax.pie(category_summary, labels=category_summary.index, autopct='%1.1f%%', startangle=90)
    ax.axis("equal")
    st.pyplot(fig)
else:
    st.info("No data to display yet.")
