import streamlit as st

from utils.loader import load_data
from utils.ai_summary import generate_summary

st.set_page_config(
    page_title="AI Customer 360",
    layout="wide"
)

crm, support, emails, slack, usage = load_data()

st.markdown("""
# 🤖 AI Customer 360

### Sales • Growth • Customer Success

A unified customer intelligence platform that consolidates CRM, Support, Communication, and Product Usage data into a single actionable customer view.
""")

# ==========================
# Sidebar
# ==========================

with st.sidebar:

    st.title("🤖 AI Customer 360")

    st.caption("Customer Intelligence Dashboard")

    st.divider()

    customer = st.selectbox(
        "🔍 Select Customer",
        crm["Company_Name"]
    )

selected = crm[
    crm["Company_Name"] == customer
].iloc[0]

with st.sidebar:

    st.divider()

    st.markdown("### Customer Snapshot")

    st.write(f"**Plan:** {selected['Plan']}")
    st.write(f"**Industry:** {selected['Industry']}")
    st.write(f"**MRR:** ${selected['MRR']:,}")
    st.write(f"**Owner:** {selected['Account_Owner']}")

    st.divider()

    st.markdown("### Connected Data Sources")

    st.success("✔ CRM")
    st.success("✔ Support")
    st.success("✔ Emails")
    st.success("✔ Slack")
    st.success("✔ Product Usage")
    

st.divider()

st.subheader("🏢 Customer Overview")

col1, col2 = st.columns(2)

with col1:
    st.info(f"""
**Company:** {selected['Company_Name']}

**Industry:** {selected['Industry']}

**Plan:** {selected['Plan']}
""")

with col2:
    st.info(f"""
**MRR:** ${selected['MRR']:,}

**Owner:** {selected['Account_Owner']}

**Renewal:** {selected['Renewal_Date']}
""")
    
# with col3:
#     status = selected["Account_Status"]

#     if status == "Active":
#         st.success("🟢 Active Account")

#     elif status == "At Risk":
#         st.error("🔴 At Risk")

#     else:
#         st.warning("🟡 Attention Required")


customer_id = selected["Customer_ID"]

customer_support = support[
    support["Customer_ID"] == customer_id
]

customer_emails = emails[
    emails["Customer_ID"] == customer_id
]

customer_slack = slack[
    slack["Customer_ID"] == customer_id
]

customer_usage = usage[
    usage["Customer_ID"] == customer_id
]

st.divider()

st.subheader("📊 Business Signals")

open_tickets = len(
    customer_support[
        customer_support["Status"] != "Closed"
    ]
)

high_priority = len(
    customer_support[
        customer_support["Priority"] == "High"
    ]
)

health = int(customer_usage.iloc[0]["Health_Score"])
if health >= 80:
    risk = "🟢 Low Risk"

elif health >= 60:
    risk = "🟡 Medium Risk"

else:
    risk = "🔴 High Risk"

st.info(f"### Account Risk\n{risk}")

feature = customer_usage.iloc[0]["Feature_Adoption"]

st.progress(feature/100)

st.caption(f"Feature Adoption: {feature}%")
logins = int(customer_usage.iloc[0]["Weekly_Logins"])

k1, k2, k3, k4 = st.columns(4)

k1.metric("Open Tickets", open_tickets)
k2.metric("High Priority", high_priority)
k3.metric("Health Score", health)
k4.metric("Weekly Logins", logins)

st.divider()

st.subheader("📂 Customer Activity")

with st.expander("📞 Support Tickets", expanded=True):

    st.dataframe(
        customer_support,
        hide_index=True,
        use_container_width=True
    )

with st.expander("📧 Customer Emails"):

    st.dataframe(
    customer_support,
    hide_index=True,
    use_container_width=True
)

with st.expander("💬 Slack Notes"):

    st.dataframe(
    customer_support,
    hide_index=True,
    use_container_width=True
)

with st.expander("📈 Product Usage"):

    st.dataframe(
    customer_support,
    hide_index=True,
    use_container_width=True
)


with st.spinner("🧠 Generating customer intelligence..."):

    ai_summary = generate_summary(
        selected,
        customer_support,
        customer_emails,
        customer_slack,
        customer_usage
    )

st.divider()

st.subheader("🧠 Customer Intelligence Summary")

st.markdown(ai_summary)

st.divider()

st.caption(
    "Prototype developed for the Volopay Growth Squad Assessment • Customer Intelligence Dashboard"
)