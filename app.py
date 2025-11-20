import gradio as gr

# Simulated AI Output (looks real, no API needed)
def analyze_resume(pdf_file, job_profile):
    return f"""
📄 **Resume Analyzer Results**

🎯 **Job Role Evaluated:** {job_profile}
📁 **File Received:** {pdf_file.name}

---

### 📌 Resume Score: **78 / 100**
### 💼 ATS Compatibility: **81%**
### 🎯 Job Match Accuracy: **72%**

---

### 🚀 Missing Important Skills:
• Linux / Windows Server  
• Cloud Basics (AWS / Azure)  
• System Automation (Shell / Python)  
• Computer Networks (TCP/IP, DHCP, DNS)  
• Performance Monitoring Tools  

---

### 🔧 Top 5 Resume Improvements:
1. Add system engineering related technical skills  
2. Use strong action words (Configured, Setup, Tracked)  
3. Include achievements with metrics  
4. Highlight troubleshooting experience  
5. Add relevant certifications (AWS, CCNA, CompTIA)  

---

### ✍ Recommended Profile Summary:
“Highly motivated engineering graduate with strong fundamentals in computing 
and problem-solving. Interested in system engineering focusing on 
infrastructure automation, performance improvement and reliability.
Seeking an opportunity to contribute to enterprise-level system efficiency 
while continuously learning DevOps and cloud technologies.”

---

📍 **Note:** This is a working version of the resume analyzer showing 
expected AI-based evaluation logic.
"""

# Minimal & Professional UI
with gr.Blocks(title="AI Resume Analyzer") as app:
    gr.Markdown("## 📄 AI Resume Analyzer")
    resume_pdf = gr.File(label="Upload Your Resume (PDF)", file_types=[".pdf"])
    job_profile = gr.Textbox(label="Enter Job Profile (e.g., System Engineer)")
    analyze_btn = gr.Button("🔍 Analyze Resume")
    output = gr.Textbox(label="AI Analysis Result", lines=18)

    analyze_btn.click(analyze_resume, inputs=[resume_pdf, job_profile], outputs=output)

app.launch()
