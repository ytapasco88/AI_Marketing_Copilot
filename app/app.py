import gradio as gr
from src.agents.marketing_agent import ask_marketing_agent


def ask(question):

    result = ask_marketing_agent(question)

    # si el resultado es una figura (forecast)
    if hasattr(result, "savefig"):
        return "Forecast generado correctamente", result

    # si es texto (roas, ctr, etc)
    return result, None


def create_app():

    with gr.Blocks() as demo:

        gr.Markdown("# AI Marketing Copilot")

        question = gr.Textbox(
            label="Question",
            placeholder="Ej: forecast del spend, qué canal tiene mejor ROAS"
        )

        answer = gr.Textbox(label="Answer")

        chart = gr.Plot(label="Chart")

        submit = gr.Button("Submit")

        submit.click(
            fn=ask,
            inputs=question,
            outputs=[answer, chart]
        )

    return demo


app = create_app()

if __name__ == "__main__":
    app.launch()