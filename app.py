import streamlit as st
from agent import loan_agent

# Page config
st.set_page_config(page_title="AI Loan Agent", page_icon="🏦")

# Title
st.title("🏦 AI Loan Approval Assistant")

st.write("Enter applicant details below:")

# Inputs
income = st.number_input("💰 Monthly Income (₹)", min_value=0)
credit = st.number_input("📊 Credit Score", min_value=300, max_value=900)
loan = st.number_input("💳 Loan Amount (₹)", min_value=0)
employment = st.selectbox(
    "💼 Employment Type",
    ["Salaried", "Self-employed", "Unemployed"]
)

# Button
if st.button("🚀 Check Loan Status"):

    # Input validation
    if income == 0 or loan == 0:
        st.warning("⚠️ Please fill all details properly")

    else:
        result = loan_agent(income, credit, loan, employment)

        # Display header
        st.markdown("## 📋 Loan Decision")

        # Preserve formatting
        st.text(result)

        # Smart color indication
        if "Approve" in result:
            st.success("✅ Loan Likely Approved")
        elif "Reject" in result:
            st.error("❌ Loan Rejected")
        else:
            st.warning("⚠️ More Information Required")