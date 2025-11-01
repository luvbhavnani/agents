import importlib
import sys
import os
# -------------------------------
# Reload modules to ensure latest code is used
# -------------------------------
try:
    import research_manager
    importlib.reload(research_manager)
    from research_manager import ResearchManager
except ImportError:
    print("Failed to import research_manager")
    raise

import gradio as gr
from dotenv import load_dotenv

from research_manager import ResearchManager

load_dotenv(override=True)

print("Running latest deep_research.py1")

rm = ResearchManager()

# Track whether we have already generated a clarifying question
session_state = {"clarifying_question": None}

async def run(query: str, user_answer: str):
    """
    Single Run button:
    - First click: generate clarifying question
    - Second click: run full research using user answer
    """
    if session_state["clarifying_question"] is None:
        # Step 1: generate clarifying question
        question = await rm.clarify(query)
        session_state["clarifying_question"] = question
        yield f"Clarifying question:\n{question}"
    else:
        # Step 2: Run final research
        question = session_state["clarifying_question"]
        answer = user_answer.strip()
        async for chunk in rm.run(query, question, answer):
            yield chunk
        # Clear session for next query
        session_state["clarifying_question"] = None


async def clarify(query: str):
    async for question in ResearchManager().clarify(query):
        yield question

with gr.Blocks(theme=gr.themes.Default(primary_hue="sky")) as ui:
    gr.Markdown("# Deep Research")
    query_textbox = gr.Textbox(label="What topic would you like to research?")


    # User provides answer to the clarification question
    answer_box = gr.Textbox(label="Your Answer to Clarification Question")

    # Buttons
    run_button = gr.Button("Run", variant="primary")
    report = gr.Markdown(label="Report")


    run_button.click(fn=run, inputs=[query_textbox, answer_box], outputs=report)
#    query_textbox.submit(fn=run, inputs=query_textbox, outputs=report)

ui.launch(inbrowser=True)

