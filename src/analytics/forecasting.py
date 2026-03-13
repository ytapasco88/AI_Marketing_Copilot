import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt


def forecast_spend(_input=None):

    df = pd.read_csv("data/raw/paid_media_dataset.csv")

    df["date"] = pd.to_datetime(df["date"])

    spend_ts = df.groupby("date")["spend"].sum().reset_index()

    spend_ts = spend_ts.rename(columns={
        "date": "ds",
        "spend": "y"
    })

    model = Prophet()
    model.fit(spend_ts)

    future = model.make_future_dataframe(periods=90)
    forecast = model.predict(future)

    # 👇 crear la figura correctamente
    fig, ax = plt.subplots(figsize=(12,6))

    ax.plot(spend_ts["ds"], spend_ts["y"], label="Historical")
    ax.plot(forecast["ds"], forecast["yhat"], label="Forecast")

    ax.fill_between(
        forecast["ds"],
        forecast["yhat_lower"],
        forecast["yhat_upper"],
        alpha=0.3
    )

    ax.legend()
    ax.set_title("Paid Media Spend Forecast")

    return fig