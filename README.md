
# 🤖 AI-Powered Resource Allocation Demo  

This project is a **Streamlit-based demo app** that showcases how AI can assist in **resource allocation** — finding the right associate for the right project.  

It uses a **hybrid approach**:  
- **Semantic similarity** (via Azure OpenAI embeddings or TF-IDF fallback)  
- **Business rules** (availability, domain expertise, skill overlap)  
- **Explainability** (clear match percentage + reasoning)  

---

## 🚀 Features  
- 📊 View available associates and projects in an interactive dashboard  
- 🔍 Run AI-based matching and see ranked recommendations  
- ✅ Top match clearly highlighted with reasoning  
- ⚡ Caching for embeddings to speed up repeated runs  
- 🛠️ Business-rule aware scoring (availability, domain bonus, keyword boost)  

---

## 📂 Project Structure  
```
├── app.py          # Streamlit app UI  
├── matcher.py      # Matching logic (semantic + rules)  
├── data.py         # Sample associates & projects dataset  
├── requirements.txt # Dependencies  
└── cache/          # (auto-created) stores embeddings cache  
```

---

## ⚙️ Installation & Setup  

### 1. Clone the repo  
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Create & activate a virtual environment  
**Windows**  
```bash
python -m venv venv
venv\Scripts\activate
```  

**macOS/Linux**  
```bash
python3 -m venv venv
source venv/bin/activate
```  

### 3. Install dependencies  
```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Environment Variables (for Azure AI)  

If you want to use **Azure OpenAI embeddings**:  

**Linux / macOS**  
```bash
export AZURE_OPENAI_ENDPOINT="https://<your-resource>.openai.azure.com/"
export AZURE_OPENAI_KEY="your_azure_key"
export AZURE_OPENAI_EMBEDDING_MODEL="text-embedding-3-small"
```  

**Windows (PowerShell)**  
```powershell
$env:AZURE_OPENAI_ENDPOINT="https://<your-resource>.openai.azure.com/"
$env:AZURE_OPENAI_KEY="your_azure_key"
$env:AZURE_OPENAI_EMBEDDING_MODEL="text-embedding-3-small"
```

⚠️ **Do not hardcode keys**. Always use environment variables or secret managers.  

---

## ▶️ Run the App  
```bash
streamlit run app.py
```

The app will:  
- Load associates & projects  
- Compute embeddings (if Azure configured)  
- Rank associates per project  
- Display results in a Streamlit UI  

---

## 📊 Example Output  

**Project: Banking API Integration**  
- ✅ Ashish — 90% fit (semantic similarity + matched skills: Azure)  
- Priya — 70% fit (semantic match via Cloud)  
- Ravi — 10% fit (currently unavailable)  

---

## 🛠️ Troubleshooting  
- If Azure packages throw errors → uninstall them and rely on TF-IDF fallback.  
- First run may take longer (embeddings cache is created). Subsequent runs are faster.  
- Keep dataset small during hackathons to avoid API limits.  

---

## 🌟 Next Improvements  
- 🔍 Deeper Azure AI integration for contextual matching  
- 📑 Explainability panel (top contributing tokens)  
- 📅 Availability windows (date-based allocation)  
- 📝 Audit logs for Responsible AI compliance  
- 🔽 UI filters (domain, experience years)  

---

## 📜 License  
MIT License – feel free to use, adapt, and improve!  
