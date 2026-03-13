import pandas as pd
import matplotlib.pyplot as plt


def get_roas_by_channel(_input=None):

    df = pd.read_csv("data/raw/paid_media_dataset.csv")

    df["ROAS"] = df["revenue"] / df["spend"]

    roas = df.groupby("channel")["ROAS"].mean().sort_values()

    roas.plot(kind="barh", figsize=(8,5))

    plt.title("ROAS by Channel")

    plt.show()

    return "Gráfico de ROAS generado"


def get_ctr_by_campaign(_input=None):

    df = pd.read_csv("data/raw/paid_media_dataset.csv")

    df["CTR"] = df["clicks"] / df["impressions"]

    ctr = df.groupby("campaign_name")["CTR"].mean()

    ctr.plot(kind="bar", figsize=(8,5))

    plt.title("CTR by Campaign")

    plt.show()

    return "Gráfico de CTR generado"