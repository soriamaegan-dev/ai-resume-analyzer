# 🎯 AI Resume Analyzer

An AI-powered career coach that analyzes your resume against any job 
description and provides instant, actionable feedback across 6 dimensions.

## 🌐 Live Demo
👉 [Try it on Hugging Face Spaces](https://huggingface.co/spaces/Mae-Mae/ai-resume-analyzer)

## 📖 About
Upload your resume PDF and paste any job description to get comprehensive 
AI-powered career coaching. The analyzer uses Qwen 72B — one of the most 
powerful open-source LLMs available — to provide expert-level feedback 
that rivals paid career coaching services.

## 🚀 Features

| Feature | Description |
|---------|-------------|
| 📊 **Match Score** | Get a 0-100 compatibility score between your resume and the job |
| 🔍 **Missing Skills** | Identify the top 5 skills you need to add to your resume |
| ✍️ **Resume Improvements** | AI rewrites your bullet points to match the job description |
| 📝 **Cover Letter** | Generates a personalized cover letter in seconds |
| 🎤 **Interview Prep** | Predicts the top 5 interview questions with answer tips |
| 🤖 **ATS Score** | Analyzes ATS compatibility with specific recommendations |

## 🛠️ Tech Stack
- **LLM**: Qwen/Qwen2.5-72B-Instruct via HuggingFace Router API
- **Interface**: Gradio
- **PDF Processing**: PyPDF
- **API**: HuggingFace Inference API

## 📂 Project Structure
```
ai-resume-analyzer/
├── app.py              # Main Gradio application
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## 🔧 Run Locally

### Step 1 — Clone the repo
```bash
git clone https://github.com/soriamaegan-dev/ai-resume-analyzer
cd ai-resume-analyzer
```

### Step 2 — Create virtual environment
```bash
python3.11 -m venv my_env
source my_env/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install gradio pypdf requests
```

### Step 4 — Set your HuggingFace token
```bash
export HF_TOKEN="your_huggingface_token_here"
```

### Step 5 — Run the app
```bash
python3 app.py
```

Then open `http://localhost:7860` in your browser.

## 🔑 Getting a HuggingFace Token
1. Go to `https://huggingface.co/settings/tokens`
2. Click **"New token"**
3. Name it and select **Write** role
4. Copy and use as `HF_TOKEN`

## 💡 How to Use
1. Upload your **PDF resume**
2. Paste the **full job description**
3. Click **🚀 Analyze My Resume**
4. Wait 1-2 minutes for results
5. Explore all **6 analysis tabs**

## 🤖 Why Qwen 72B?
Qwen2.5-72B-Instruct is one of the most powerful open-source LLMs available,
rivaling GPT-4 in many benchmarks — and it's completely free to use via
the HuggingFace Router API!

## ⚠️ Important Notes
- Upload PDF resumes only (not scanned images)
- Keep your HF token private — never commit it to GitHub
- For HF Spaces deployment add token as a **Secret** in Space settings
- Analysis takes 1-2 minutes as it runs 6 separate AI analyses

## 📚 What I Learned
- How to call HuggingFace Router API directly with requests
- How to build multi-tab Gradio interfaces
- How to extract and process PDF text with PyPDF
- How to build a practical AI tool people actually use
- How to securely manage API tokens
- How to deploy to Hugging Face Spaces

## 🎓 Built With
IBM AI Developer Professional Certificate skills including:
Python, Flask, Gradio, HuggingFace, LangChain, REST APIs

## 🔮 Future Improvements
- [ ] LinkedIn profile analyzer
- [ ] Salary range predictor
- [ ] Resume scoring history
- [ ] Multiple resume comparison
- [ ] Job search recommendations
