from langchain.tools import Tool

from src.analytics.metrics import get_roas_by_channel, get_ctr_by_campaign
from src.analytics.forecasting import forecast_spend


tools = [

    Tool(
        name="ROAS_by_channel",
        func=get_roas_by_channel,
        description="Muestra qué canal tiene mejor ROAS"
    ),

    Tool(
        name="CTR_by_campaign",
        func=get_ctr_by_campaign,
        description="Muestra CTR promedio por campaña"
    ),

    Tool(
        name="Spend_forecast",
        func=forecast_spend,
        description="Genera forecast del spend de marketing"
    )
]