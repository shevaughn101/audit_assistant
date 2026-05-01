# Quick Start Guide - AI Audit Assistant

Get up and running in 5 minutes!

## 1️⃣ Get Your API Key (1 minute)

1. Go to → https://aistudio.google.com/app/apikey
2. Sign in with Google
3. Click **"Create API Key"**
4. Copy the key

## 2️⃣ Run Setup (2 minutes)

**On Windows:**
```bash
run setup.bat
```

**On Mac/Linux:**
```bash
chmod +x setup.bat  # if needed
python3 -m pip install -r requirements.txt
```

When prompted, paste your API key.

## 3️⃣ Launch Application (1 minute)

**On Windows:**
```bash
run.bat
```

**On Mac/Linux:**
```bash
python3 gui.py
```

## 4️⃣ Analyze a Document (1 minute)

1. Click **"Browse"** button
2. Select a business document (.txt, .pdf, or .docx)
3. Enter your question in the Query section
4. Click **"🔍 Analyze Document"**
5. Wait for results (10-30 seconds)
6. Click **"📋 Copy Results"** to copy or **"💾 Save Results"** to save

---

## Example Queries

- "What processes can be automated with AI?"
- "Identify efficiency gaps and AI opportunities"
- "How can M365 Copilot improve this workflow?"
- "What is the ROI of embedding AI here?"
- "List strategic AI adoption recommendations"

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Python not found" | Install Python 3.8+ from python.org |
| "API Key Invalid" | Verify key at aistudio.google.com/app/apikey |
| "Document not found" | Check file path and permissions |
| "Connection timeout" | Check internet, try again |

---

## Next Steps

- 📖 Read [README.md](README.md) for full documentation
- 💻 See [INSTALLATION.md](INSTALLATION.md) for advanced setup
- 👨‍💻 Check [DEVELOPER.md](DEVELOPER.md) if contributing

---

**Need Help?** → Create an issue on [GitHub](https://github.com/shevaughn101/audit_assistant/issues)
