import gradio as gr

with gr.Blocks() as demo:
    gr.Markdown("# Interaction Test")

    gr.Dropdown(
        choices=["male", "female"],
        label="Dropdown Test",
        interactive=True
    )

    gr.Radio(
        choices=["male", "female"],
        label="Radio Test",
        interactive=True
    )

    gr.Button("Test Button")

demo.launch()