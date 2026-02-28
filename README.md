# AI-Based Automated UML Diagram Generator

A comprehensive full-stack application for automatically generating UML diagrams from Software Requirements Specification (SRS) documents using AI and NLP techniques.

## 🎯 Project Overview

This application combines **Natural Language Processing (NLP)** and **Large Language Models (LLM)** to:

1. **Preprocess SRS Documents** - Extract and clean text from PDF, DOCX, TXT documents
2. **Perform Analysis** - Conduct syntactic and semantic analysis using spaCy and NLTK
3. **Extract Components** - Identify UML-relevant classes, interfaces, and entities
4. **Detect Relationships** - Classify relationships (association, aggregation, inheritance, etc.)
5. **Generate Diagrams** - Create UML diagrams in PlantUML and XML formats
6. **Score Confidence** - Provide confidence scores for each generated component
7. **Human-in-Loop** - Enable corrections and refinements through interactive UI

## 📋 Project Objectives

✅ Automatically preprocess SRS documents  
✅ Perform syntactic and semantic analysis  
✅ Identify UML-relevant components  
✅ Classify relationships (association, aggregation, inheritance)  
✅ Generate UML diagrams in standard formats (PlantUML, XML)  
✅ Provide confidence score for each generated component  
✅ Allow human-in-the-loop corrections  

## 🏗️ Project Structure

```
AI based UML Diagram Generator/
├── backend/                          # Python FastAPI Backend
│   ├── app/
│   │   ├── core/                     # Configuration & settings
│   │   │   ├── config.py
│   │   │   └── __init__.py
│   │   ├── models/                   # Pydantic schemas
│   │   │   ├── schemas.py
│   │   │   └── __init__.py
│   │   ├── nlp/                      # NLP Processing
│   │   │   ├── processor.py
│   │   │   └── __init__.py
│   │   ├── generators/               # Diagram Generators
│   │   │   ├── diagram_generators.py
│   │   │   └── __init__.py
│   │   ├── services/                 # Business Logic
│   │   │   ├── uml_service.py
│   │   │   └── __init__.py
│   │   ├── routes/                   # API Routes
│   │   │   ├── diagram_routes.py
│   │   │   └── __init__.py
│   │   └── __init__.py
│   ├── main.py                       # FastAPI Application Entry Point
│   ├── requirements.txt              # Python Dependencies
│   ├── run_tests.py                  # Test Runner
│   └── .env.example                  # Environment Variables Example
│
├── frontend/                         # React.js Frontend
│   ├── src/
│   │   ├── components/               # React Components
│   │   │   ├── DocumentUpload.jsx
│   │   │   ├── DiagramViewer.jsx
│   │   │   └── Navigation.jsx
│   │   ├── pages/                    # Page Components
│   │   │   ├── HomePage.jsx
│   │   │   └── GalleryPage.jsx
│   │   ├── services/                 # API Services
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── index.css
│   │   └── store.js                  # Zustand State Management
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── .env.example
│   └── .gitignore
│
├── README.md                         # Project Documentation
└── .env.example                      # Root Environment Example
```

## 🛠️ Technology Stack

### Backend
- **Framework**: FastAPI (Python)
- **NLP**: spaCy, NLTK
- **LLM Integration**: LangChain, OpenAI
- **Diagram Generation**: PlantUML, XML
- **Server**: Uvicorn

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **State Management**: Zustand
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios
- **UI Components**: React Router, Lucide Icons

### Core Dependencies
- Python 3.8+
- Node.js 16+
- spaCy, NLTK, LangChain
- FastAPI, Uvicorn
- React, Vite

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- pip (Python package manager)
- npm (Node package manager)

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download spaCy model**
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Create .env file** (copy from .env.example)
   ```bash
   cp .env.example .env
   ```

6. **Run backend**
   ```bash
   python main.py
   ```
   Backend will run on `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Create .env file** (copy from .env.example)
   ```bash
   cp .env.example .env
   ```

4. **Run development server**
   ```bash
   npm run dev
   ```
   Frontend will run on `http://localhost:3000` or `http://localhost:5173`

## 📡 API Endpoints

### Health & Status
- `GET /api/v1/health` - Health check
- `GET /api/v1/status` - Application status

### Documents
- `POST /api/v1/documents/upload` - Upload SRS document
  - Request: `multipart/form-data` with file
  - Response: `{ "status", "document_id", "filename", "message" }`

### Diagram Generation
- `POST /api/v1/diagrams/generate` - Generate UML diagrams
  - Request: `{ "document_id", "diagram_types", "include_confidence_scores", "min_confidence_threshold" }`
  - Response: `DiagramGenerationResponse`

- `GET /api/v1/diagrams/{diagram_id}` - Retrieve diagram
- `GET /api/v1/diagrams/{diagram_id}/plantuml/{diagram_type}` - Get PlantUML code
- `GET /api/v1/diagrams/{diagram_id}/xml/{diagram_type}` - Get XML representation

### Corrections
- `POST /api/v1/diagrams/{diagram_id}/corrections` - Apply corrections
  - Request: `CorrectionRequest`
  - Response: `CorrectionResponse`

## 🔄 Workflow

1. **Upload SRS Document**
   - User uploads PDF/DOCX/TXT document
   - Backend preprocesses and stores document

2. **Analyze Document**
   - NLP processor extracts entities and relationships
   - Generates confidence scores

3. **Generate Diagrams**
   - Creates PlantUML code
   - Generates XML representation
   - Produces visual preview

4. **Review & Correct**
   - User reviews generated diagrams
   - Can apply corrections through UI
   - System updates confidence scores

5. **Export**
   - Download PlantUML code
   - Export XML format
   - Generate visualization (SVG/PNG)

## 🧠 NLP Processing Pipeline

### 1. Preprocessing
- Text normalization
- Whitespace cleaning
- Special character removal

### 2. Entity Extraction
- Named Entity Recognition (NER)
- Noun phrase extraction
- Capitalization analysis

### 3. Relationship Detection
- Syntactic pattern matching
- Semantic relationship extraction
- Multiplicity inference

### 4. Confidence Scoring
- Component frequency analysis
- Context relevance scoring
- Capitalization checks
- Text source validation

## 📊 Output Formats

### 1. PlantUML
```
@startuml
class Customer {
  id: String
  name: String
  getOrders()
}
class Order {
  id: String
  date: Date
}
Customer --> Order
@enduml
```

### 2. XML (Custom Format)
```xml
<uml_diagram id="diag_123" title="System Diagram" type="class_diagram">
  <components>
    <component id="comp_1" name="Customer" type="Class" confidence="0.92">
      <attributes>
        <attribute>id</attribute>
        <attribute>name</attribute>
      </attributes>
      <methods>
        <method>getOrders</method>
      </methods>
    </component>
  </components>
  <relationships>
    <relationship id="rel_1" type="association" confidence="0.85">
      <from>Customer</from>
      <to>Order</to>
    </relationship>
  </relationships>
</uml_diagram>
```

## 🎛️ Configuration

### Backend Configuration (backend/.env)
```
DEBUG=True
SPACY_MODEL=en_core_web_sm
MIN_CONFIDENCE_THRESHOLD=0.5
CORS_ORIGINS=["http://localhost:3000"]
```

### Frontend Configuration (frontend/.env)
```
VITE_API_URL=http://localhost:8000/api/v1
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
python run_tests.py
```

## 📚 NLP Components

### spaCy
- Tokenization
- Part-of-speech tagging
- Named entity recognition
- Linguistic features extraction

### NLTK
- Sentence tokenization
- Word tokenization
- Noun extraction
- Semantic analysis

### Pattern Matching
- Regex-based relationship detection
- UML keyword identification
- Multiplicity extraction

## 🚀 Future Enhancements

- [ ] Support for sequence diagrams
- [ ] State machine diagram generation
- [ ] Activity diagram support
- [ ] Advanced LLM integration (GPT-4)
- [ ] Real-time diagram collaboration
- [ ] Version control for diagrams
- [ ] Export to PlantUML online
- [ ] Dark mode UI
- [ ] Docker containerization
- [ ] CI/CD integration

## 📝 License

MIT License - Open source and free to use

## 👨‍💻 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a pull request

## 📧 Support & Contact

For issues, suggestions, or questions:
- Open an issue on GitHub
- Contact the development team

## 🎓 References

- [PlantUML Documentation](http://plantuml.com/)
- [spaCy Documentation](https://spacy.io/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [UML Standards](https://www.omg.org/spec/UML/)

---

**Version**: 1.0.0  
**Last Updated**: February 23, 2026  
**Status**: Active Development
