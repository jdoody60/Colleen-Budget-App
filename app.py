import streamlit as st

st.title("Zero-Based Budgeting Tool")

# Input for the paycheck amount
paycheck = st.number_input("Enter Paycheck Amount:", min_value=0.0, step=10.0)

# Constants
FIXED_BILLS = 462.25
TITHE_RATE = 0.10
SAVINGS_GOAL_RATE = 0.30

# Calculations
tithe = paycheck * TITHE_RATE
target_savings = paycheck * SAVINGS_GOAL_RATE
available_after_bills = paycheck - FIXED_BILLS - tithe

# Self-Correction Logic
actual_savings = min(target_savings, available_after_bills)
remainder = available_after_bills - actual_savings

# Display
st.subheader("Monthly Breakdown")
st.write(f"**Tithe:** ${tithe:,.2f}")
st.write(f"**Fixed Bills:** ${FIXED_BILLS:,.2f}")
st.write(f"**Calculated Savings:** ${actual_savings:,.2f}")

if remainder > 0:
    st.success(f"Budget Balanced! Remainder: ${remainder:,.2f} (Buffer)")
elif remainder == 0:
    st.info("Perfectly Zero-Based.")
else:
    st.error(f"Deficit! You are short by ${abs(remainder):,.2f}")