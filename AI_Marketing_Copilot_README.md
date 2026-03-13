# AI Marketing Copilot

AI Marketing Copilot is an experimental **AI-powered analytics
assistant** designed to analyze paid media marketing data, answer
analytical questions, and generate visual insights such as performance
metrics and forecasting.

The project combines **Data Engineering, Machine Learning, and AI
Agents** to create an interactive analytics copilot capable of assisting
marketing and growth teams.

------------------------------------------------------------------------

# Project Overview

The application allows users to:

-   Ask questions about marketing performance
-   Visualize campaign metrics
-   Generate marketing spend forecasts
-   Explore marketing datasets interactively

Example questions:

-   What channel has the best ROAS?
-   Show CTR by campaign
-   Forecast marketing spend for the next 90 days

------------------------------------------------------------------------

# Architecture

User Question\
↓\
AI Agent (LangChain)\
↓\
Analytics Tools (Python functions)\
↓\
Metrics / Forecast Models\
↓\
Visualization Interface (Gradio)

------------------------------------------------------------------------

# Project Structure

    AI_Marketing_Copilot
    │
    ├── app
    │   └── app.py
    │
    ├── data
    │   └── raw
    │       └── paid_media_dataset.csv
    │
    ├── notebooks
    │   └── exploration.ipynb
    │
    ├── scripts
    │   └── generate_dataset.py
    │
    ├── src
    │   ├── agents
    │   │   └── marketing_agent.py
    │   │
    │   ├── analytics
    │   │   ├── metrics.py
    │   │   └── forecasting.py
    │
    └── README.md

------------------------------------------------------------------------

# Key Components

## Dataset

The dataset simulates digital marketing campaigns containing:

-   date
-   channel
-   campaign_name
-   impressions
-   clicks
-   spend
-   revenue

Marketing channels included:

-   Google Ads
-   Facebook Ads
-   Instagram Ads
-   YouTube Ads
-   Programmatic

------------------------------------------------------------------------

# Metrics Implemented

### ROAS (Return on Ad Spend)

ROAS = revenue / spend

This metric evaluates marketing efficiency by channel.

### CTR (Click Through Rate)

CTR = clicks / impressions

Measures how effective campaigns are at generating clicks.

------------------------------------------------------------------------

# Forecasting

The project uses **Prophet** to forecast marketing spend.

Steps:

1.  Aggregate spend by date
2.  Train Prophet time series model
3.  Generate a 90‑day forecast
4.  Visualize forecast with historical data

------------------------------------------------------------------------

# AI Agent

The AI agent is implemented using **LangChain**.

It selects the appropriate analytical tool based on the user's question.

Available tools:

-   forecast_spend
-   get_roas_by_channel
-   get_ctr_by_campaign

Example:

User:

    forecast del spend

Agent executes:

    forecast_spend()

------------------------------------------------------------------------

# User Interface

The interface is built with **Gradio**.

Capabilities:

-   Ask questions in natural language
-   Receive answers from the AI agent
-   Display generated charts dynamically

Example:

User:

    What channel has the best ROAS?

AI:

-   Computes metric
-   Returns visualization

------------------------------------------------------------------------

# Installation

Clone the repository

    git clone <repository-url>
    cd AI_Marketing_Copilot

Create environment

    conda create -n ai_marketing_copilot python=3.11
    conda activate ai_marketing_copilot

Install dependencies

    pip install pandas matplotlib prophet gradio langchain langchain-openai plotly

------------------------------------------------------------------------

# Running the Application

From the root project directory:

    python -m app.app

Then open:

    http://127.0.0.1:7860

------------------------------------------------------------------------

# Example Queries

    forecast del spend

    show CTR by campaign

    what channel has the best ROAS

------------------------------------------------------------------------

# Technologies

-   Python
-   Pandas
-   Prophet
-   Matplotlib
-   LangChain
-   Gradio

------------------------------------------------------------------------

# Future Improvements

Possible enhancements:

-   Chat-style interface
-   Conversational memory
-   Full dataframe analysis agent
-   Marketing KPI recommendations
-   Deployment to cloud
-   Integration with real marketing APIs

------------------------------------------------------------------------

# Purpose

This project demonstrates how to combine:

-   Data Engineering
-   Machine Learning
-   AI Agents
-   Interactive Interfaces

to build an **AI-powered analytics copilot for marketing data**.
