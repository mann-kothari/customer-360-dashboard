import pandas as pd


def generate_summary(customer, support, emails, slack, usage):

    company = customer["Company_Name"]
    plan = customer["Plan"]
    industry = customer["Industry"]
    mrr = customer["MRR"]
    renewal = customer["Renewal_Date"]

    health = int(usage.iloc[0]["Health_Score"])
    logins = int(usage.iloc[0]["Weekly_Logins"])
    adoption = int(usage.iloc[0]["Feature_Adoption"])

    open_tickets = support[support["Status"] != "Closed"]

    high_priority = support[support["Priority"] == "High"]

    negative_emails = emails[
        emails["Sentiment"] == "Negative"
    ]

    risks = []

    opportunities = []

    # ---------- Risks ----------

    if len(high_priority) > 0:
        risks.append(
            f"{len(high_priority)} high-priority support ticket(s) require attention."
        )

    if len(open_tickets) > 2:
        risks.append(
            "Multiple unresolved support tickets."
        )

    if health < 60:
        risks.append(
            "Customer health score is below the desired threshold."
        )

    if logins < 20:
        risks.append(
            "Low weekly product usage."
        )

    if len(negative_emails) > 0:
        risks.append(
            "Recent customer communication indicates dissatisfaction."
        )

    if len(risks) == 0:
        risks.append("No major business risks detected.")

    # ---------- Opportunities ----------

    if health > 85:
        opportunities.append(
            "Excellent customer health. Upsell opportunity."
        )

    if adoption > 80:
        opportunities.append(
            "Strong product adoption."
        )

    if logins > 80:
        opportunities.append(
            "Highly engaged customer."
        )

    if len(opportunities) == 0:
        opportunities.append(
            "Monitor engagement before recommending expansion."
        )

    # ---------- Next Best Action ----------

    if health < 60:

        next_action = (
            "Schedule a Customer Success call within 48 hours "
            "and resolve outstanding issues."
        )

    elif len(high_priority) > 0:

        next_action = (
            "Prioritize resolution of high-priority support tickets."
        )

    elif health > 85:

        next_action = (
            "Initiate an upsell or expansion conversation."
        )

    else:

        next_action = (
            "Maintain regular customer engagement and monitor account health."
        )

    summary = f"""
### 🤖 Customer Summary

**{company}** is a **{plan}** customer in the **{industry}** industry generating **${mrr:,} MRR**.

The account currently has a **Health Score of {health}**, **{logins} weekly logins**, and **{adoption}% feature adoption**.

The renewal date is **{renewal}**.

---

### ⚠ Risks

"""

    for r in risks:
        summary += f"- {r}\n"

    summary += "\n---\n\n### 🚀 Opportunities\n\n"

    for o in opportunities:
        summary += f"- {o}\n"

    summary += f"""

---

### ✅ Next Best Action

{next_action}
"""

    return summary