import pandas as pd


def load_data():
    crm = pd.read_csv("data/crm.csv")
    support = pd.read_csv("data/support.csv")
    emails = pd.read_csv("data/emails.csv")
    slack = pd.read_csv("data/slack.csv")
    usage = pd.read_csv("data/usage.csv")

    return crm, support, emails, slack, usage