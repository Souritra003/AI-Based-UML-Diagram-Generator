# START HERE 👋

Welcome to the **AI-Based UML Diagram Generator** project!

This file serves as your entry point. Choose what you need below:

---

## ⚡ I Want to Get Started NOW (5 minutes)
→ [Read QUICKSTART.md](QUICKSTART.md)

Quick setup instructions and immediate testing.

---

## 📖 I Want Full Documentation
→ [Read README.md](README.md)

Complete project overview, objectives, and detailed explanation.

---

## 🏗️ I Want to Understand the Architecture
→ [Read ARCHITECTURE.md](ARCHITECTURE.md)

System design, data flow, components, and scalability.

---

## 📡 I Want API Details
→ [Read API.md](API.md)

All endpoints, request/response formats, and examples.

---

## 👨‍💻 I Want to Contribute Code
→ [Read DEVELOPMENT.md](DEVELOPMENT.md)

Code standards, testing, and development guidelines.

---

## 📊 I Want a Quick Summary
→ [Read PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

Project metrics, deliverables, and status overview.

---

## 🔍 I Want to Test with Sample Data
→ [Use SAMPLE_SRS.txt](SAMPLE_SRS.txt)

Example SRS document for testing the system.

---

## 📋 Project Structure Overview

```
AI based UML Diagram Generator/
├── backend/              # Python FastAPI backend
├── frontend/             # React.js frontend
├── README.md             # Main documentation
├── API.md               # API reference
├── ARCHITECTURE.md      # System design
├── DEVELOPMENT.md       # Developer guide
├── QUICKSTART.md        # Quick start guide
├── PROJECT_SUMMARY.md   # Summary & metrics
├── SAMPLE_SRS.txt       # Test document
└── START_HERE.md        # This file
```

---

## 🚀 Installation (3 Steps)

### Step 1: Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### Step 2: Frontend
```bash
cd frontend
npm install
```

### Step 3: Run
```bash
# Terminal 1
cd backend && python main.py

# Terminal 2
cd frontend && npm run dev
```

→ Visit http://localhost:3000

---

## ✨ What This Project Does

This system **automatically generates UML diagrams** from SRS documents:

1. **Upload** an SRS document (PDF, DOCX, TXT)
2. **Analyze** it with NLP (spaCy + NLTK)
3. **Extract** UML components and relationships
4. **Generate** diagrams in PlantUML & XML
5. **Visualize** with confidence scores
6. **Correct** using human-in-the-loop UI
7. **Download** in multiple formats

---

## 🎯 Key Features

✅ Automatic document preprocessing  
✅ Entity & relationship extraction  
✅ Confidence scoring system  
✅ PlantUML code generation  
✅ XML/XMI export  
✅ Web-based UI  
✅ Diagram corrections  
✅ REST API  

---

## ❓ Common Questions

### Q: What format files does it accept?
A: PDF, DOCX, TXT, DOC (max 10MB)

### Q: How do I provide my own SRS?
A: Use the upload interface in the web app or submit via API

### Q: Can I modify the generated diagrams?
A: Yes! Use the edit feature in the Gallery page

### Q: What output formats are supported?
A: PlantUML code, XML (custom), JSON representation

### Q: Is there authentication?
A: Not in the default setup. Add JWT for production.

### Q: Can I use this commercially?
A: Yes, it's MIT licensed - open source and free.

---

## 🆘 Need Help?

1. **Installation issues?** → Check QUICKSTART.md troubleshooting
2. **API questions?** → See API.md for all endpoints
3. **Architecture questions?** → Read ARCHITECTURE.md
4. **Code standards?** → Review DEVELOPMENT.md
5. **Feature request?** → Open an issue on GitHub

---

## 📚 Recommended Reading Order

For **New Users** (5-10 minutes):
1. This file (START_HERE.md)
2. QUICKSTART.md
3. SAMPLE_SRS.txt (test document)

For **Developers** (30 minutes):
1. README.md
2. ARCHITECTURE.md
3. DEVELOPMENT.md
4. API.md

For **System Admins** (15 minutes):
1. README.md (Setup section)
2. ARCHITECTURE.md (Deployment section)
3. Environment configuration files

---

## 🔑 Key Technologies

- **Backend**: Python, FastAPI, spaCy, NLTK, LangChain
- **Frontend**: React, Vite, Tailwind CSS, Zustand
- **Output**: PlantUML, XML/XMI
- **Server**: Uvicorn ASGI

---

## 📊 Project Statistics

- **Total Code**: ~6,000 lines
- **Documentation**: ~2,000 lines  
- **Backend**: ~2,500 lines (Python)
- **Frontend**: ~800 lines (React)
- **Files**: 40+
- **Endpoints**: 8
- **Components**: 3
- **Services**: 4

---

## ✅ Pre-Requisites

Before starting, ensure you have:
- ✅ Python 3.8+
- ✅ Node.js 16+
- ✅ pip (Python package manager)
- ✅ npm (Node package manager)
- ✅ ~2GB disk space
- ✅ ~30 minutes setup time

---

## 🚀 Next Actions

Choose your path:

**Just want to test?**
→ Go to QUICKSTART.md

**Want to understand everything?**
→ Start with README.md

**Ready to contribute?**
→ Read DEVELOPMENT.md

**Need API docs?**
→ Check API.md

---

## 🎉 You're All Set!

Pick your starting point from above and begin exploring.

The entire project is ready to use. Happy diagramming! 🎨

---

**Version**: 1.0.0  
**Last Updated**: February 23, 2026  
**Status**: ✅ Ready to Use
