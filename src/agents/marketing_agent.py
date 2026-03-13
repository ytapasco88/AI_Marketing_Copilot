from langchain.agents import initialize_agent
from langchain.tools import Tool
from langchain_openai import ChatOpenAI

from src.analytics.metrics import get_roas_by_channel, get_ctr_by_campaign
from src.analytics.forecasting import forecast_spend


tools = [

    Tool(
        name="forecast_spend",
        func=forecast_spend,
        description="Forecast marketing spend",
        return_direct=True
    ),

    Tool(
        name="roas_channel",
        func=get_roas_by_channel,
        description="Get ROAS by channel"
    ),

    Tool(
        name="ctr_campaign",
        func=get_ctr_by_campaign,
        description="Get CTR by campaign"
    )
]


llm = ChatOpenAI(
    temperature=0
)


agent = initialize_agent(
    tools,
    llm,
    agent="zero-shot-react-description",
    verbose=True
)


def ask_marketing_agent(question):
    response = agent.invoke({"input": question})
    return response["output"]