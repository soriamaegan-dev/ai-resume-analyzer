import gradio as gr
import os
import requests
from pypdf import PdfReader

# ── Configuration ─────────────────────────────────────────────────────────────
HF_TOKEN = os.environ.get("HF_TOKEN", "")

# ── LLM Function ─────────────────────────────────────────────────────────────
def query_llm(prompt):
    """Call HuggingFace Router API directly."""
    API_URL = "https://router.huggingface.co/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {HF_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "Qwen/Qwen2.5-72B-Instruct",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 512,
        "temperature": 0.3
    }
    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        result = response.json()
        if "choices" in result:
            return result["choices"][0]["message"]["content"]
        elif "error" in result:
            return f"API Error: {result['error']}"
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"

# ── Helper Functions ──────────────────────────────────────────────────────────
def extract_text_from_pdf(pdf_file):
    """Extract text from uploaded PDF resume."""
    reader = PdfReader(pdf_file.name)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text.strip()

def analyze_resume(pdf_file, job_description):
    """Main function to analyze resume against job description."""
    if pdf_file is None:
        return "❌ Please upload a resume PDF.", "", "", "", "", ""
    if not job_description.strip():
        return "❌ Please enter a job description.", "", "", "", "", ""

    resume_text = extract_text_from_pdf(pdf_file)
    if not resume_text:
        return "❌ Could not extract text from PDF.", "", "", "", "", ""

    r = resume_text[:1500]
    j = job_description[:1500]

    # ── 1. Match Score ────────────────────────────────────────────────────────
    match_result = query_llm(f"""You are an expert ATS analyzer.
Resume: {r}
Job Description: {j}
Give a match score 0-100 and explain why in 3-4 sentences.
Format: SCORE: [number]/100\nREASON: [explanation]""")

    # ── 2. Missing Skills ─────────────────────────────────────────────────────
    missing_skills = query_llm(f"""You are an expert career coach.
Resume: {r}
Job Description: {j}
List top 5 skills in the job description MISSING from the resume as a numbered list.""")

    # ── 3. Resume Improvements ────────────────────────────────────────────────
    improvements = query_llm(f"""You are an expert resume writer.
Resume: {r}
Job Description: {j[:1000]}
Rewrite 3 resume bullet points to better match the job. Show BEFORE and AFTER for each.""")

    # ── 4. Cover Letter ───────────────────────────────────────────────────────
    cover_letter = query_llm(f"""You are an expert cover letter writer.
Resume: {r}
Job Description: {j[:1000]}
Write a professional 3-paragraph cover letter for this application.""")

    # ── 5. Interview Questions ────────────────────────────────────────────────
    interview_questions = query_llm(f"""You are an expert interviewer.
Resume: {r}
Job Description: {j[:1000]}
Predict top 5 interview questions with tips.
Format: QUESTION: [question]\nTIP: [tip]""")

    # ── 6. ATS Score ──────────────────────────────────────────────────────────
    ats_score = query_llm(f"""You are an ATS expert.
Resume: {r}
Job Description: {j[:1000]}
Analyze ATS compatibility with score 0-100, top 3 issues, and top 3 recommendations.
Format: ATS SCORE: [number]/100\nISSUES:\n[list]\nRECOMMENDATIONS:\n[list]""")

    return match_result, missing_skills, improvements, cover_letter, interview_questions, ats_score


# ── Gradio UI ─────────────────────────────────────────────────────────────────
with gr.Blocks(title="AI Resume Analyzer") as demo:

    gr.Markdown("""
    # 🎯 AI Resume Analyzer
    ### Your Personal AI Career Coach — Upload your resume and get instant feedback!
    **Features:** Match Score | Missing Skills | Resume Improvements | Cover Letter | Interview Prep | ATS Score
    """)

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 📄 Upload Your Resume")
            pdf_input = gr.File(
                label="Upload Resume (PDF)",
                file_types=[".pdf"]
            )
            gr.Markdown("### 💼 Job Description")
            job_input = gr.Textbox(
                label="Paste the job description here",
                placeholder="Copy and paste the full job description...",
                lines=10
            )
            analyze_btn = gr.Button(
                "🚀 Analyze My Resume",
                variant="primary",
                size="lg"
            )

        with gr.Column(scale=2):
            with gr.Tabs():
                with gr.Tab("📊 Match Score"):
                    match_output = gr.Textbox(
                        label="Resume vs Job Match Analysis",
                        lines=8,
                        interactive=False
                    )
                with gr.Tab("🔍 Missing Skills"):
                    skills_output = gr.Textbox(
                        label="Skills You Need to Add",
                        lines=8,
                        interactive=False
                    )
                with gr.Tab("✍️ Resume Improvements"):
                    improve_output = gr.Textbox(
                        label="AI-Improved Bullet Points",
                        lines=10,
                        interactive=False
                    )
                with gr.Tab("📝 Cover Letter"):
                    cover_output = gr.Textbox(
                        label="Generated Cover Letter",
                        lines=12,
                        interactive=False
                    )
                with gr.Tab("🎤 Interview Prep"):
                    interview_output = gr.Textbox(
                        label="Predicted Interview Questions",
                        lines=12,
                        interactive=False
                    )
                with gr.Tab("🤖 ATS Score"):
                    ats_output = gr.Textbox(
                        label="ATS Compatibility Analysis",
                        lines=10,
                        interactive=False
                    )

    analyze_btn.click(
        fn=analyze_resume,
        inputs=[pdf_input, job_input],
        outputs=[
            match_output,
            skills_output,
            improve_output,
            cover_output,
            interview_output,
            ats_output
        ],
        show_progress=True
    )

    gr.Markdown("""
    ---
    ### 💡 Tips for best results:
    - Upload a PDF resume (not a scanned image)
    - Paste the complete job description
    - Results may take 1-2 minutes to generate
    - Use the tabs to explore all analysis results
    """)

demo.launch(server_name="0.0.0.0", server_port=7860, share=True)
