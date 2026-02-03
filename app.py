import gradio as gr
from hello import get_greeting

def greet(name: str) -> str:
    """
    Gradio handler to greet a user.

    Args:
        name (str): The name provided by the user.

    Returns:
        str: The greeting returned by logic.
    """
    return get_greeting(name)

iface = gr.Interface(fn=greet, inputs="text", outputs="text")

if __name__ == "__main__":
    iface.launch()
