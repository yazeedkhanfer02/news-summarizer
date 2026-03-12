import gradio as gr
from core.summarizer import summarize_article


def handle_summarize(url: str, extra: str):
    yield from summarize_article(url, extra)


with gr.Blocks(title="📰 Sarcastic News Summarizer") as demo:

    gr.Markdown("""
    # 📰 Sarcastic News Summarizer
    *Paste any news article URL. Get a summary with personality.*
    """)

    with gr.Row():
        with gr.Column(scale=3):
            url_input = gr.Textbox(
                label="Article URL",
                placeholder="https://www.bbc.com/news/...",
            )
        with gr.Column(scale=2):
            extra_input = gr.Textbox(
                label="Extra instruction (optional)",
                placeholder="e.g. make it more dramatic, focus on the economy angle...",
            )

    summarize_btn = gr.Button("⚡ Summarize", variant="primary", size="lg")

    title_display = gr.Markdown(value="")

    summary_display = gr.Textbox(
        label="Summary",
        lines=8,
        interactive=False,
        placeholder="Your sarcastic summary will appear here..."
    )

    gr.Markdown("### 🔗 Try these:")
    with gr.Row():
        for label, sample_url in [
            ("BBC News",  "https://www.bbc.com/news"),
            ("The Verge", "https://www.theverge.com"),
        ]:
            gr.Button(label, size="sm").click(
                fn=lambda u=sample_url: u,
                outputs=url_input
            )

    summarize_btn.click(
        fn=handle_summarize,
        inputs=[url_input, extra_input],
        outputs=[title_display, summary_display]
    )

    url_input.submit(
        fn=handle_summarize,
        inputs=[url_input, extra_input],
        outputs=[title_display, summary_display]
    )


if __name__ == "__main__":
    print("🚀 Launching Sarcastic News Summarizer...")
    demo.launch()