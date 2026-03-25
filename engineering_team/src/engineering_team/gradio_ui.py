import gradio as gr

from engineering_team.main import (
    DEFAULT_CLASS_NAME,
    DEFAULT_MODULE_NAME,
    run_crew,
)


def generate_files(idea: str, requirements_text: str, module_name: str, class_name: str) -> str:
    try:
        paths = run_crew(
            idea=idea,
            requirements_text=requirements_text,
            module_name=module_name.strip() or DEFAULT_MODULE_NAME,
            class_name=class_name.strip() or DEFAULT_CLASS_NAME,
        )
        return "Generated files:\n" + "\n".join(paths)
    except Exception as e:
        return f"Error running crew:\n{e}"


with gr.Blocks(title="Engineering Team (CrewAI)") as demo:
    gr.Markdown("# Engineering Team")
    gr.Markdown("Enter an idea and/or requirements, then click **Run** to generate the backend module, tests, and a simple Gradio demo UI.")

    with gr.Row():
        idea_in = gr.Textbox(
            label="Idea (optional)",
            placeholder="e.g. Account management for a trading simulator",
            lines=3,
        )

    requirements_in = gr.Textbox(
        label="Requirements",
        placeholder="Describe what the module should do, its methods, constraints, etc.",
        lines=10,
    )

    with gr.Row():
        module_name_in = gr.Textbox(label="Module filename", value=DEFAULT_MODULE_NAME, lines=1)
        class_name_in = gr.Textbox(label="Class name", value=DEFAULT_CLASS_NAME, lines=1)

    run_btn = gr.Button("Run", variant="primary")
    out = gr.Textbox(label="Result (file paths)", lines=8, interactive=False)

    run_btn.click(
        generate_files,
        inputs=[idea_in, requirements_in, module_name_in, class_name_in],
        outputs=[out],
    )


def main() -> None:
    demo.launch()


if __name__ == "__main__":
    main()

