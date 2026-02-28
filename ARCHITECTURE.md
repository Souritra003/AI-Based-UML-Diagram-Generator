# System Architecture

## Overview

The AI-Based UML Diagram Generator follows a modern full-stack architecture with clear separation of concerns between frontend and backend.

```
┌─────────────────────────────────────────────────────────────┐
│                     Client Layer                            │
│  ┌──────────────────────────────────────────────────────┐  │
│  │          React.js Frontend Application               │  │
│  │  (Component Layer, State Management, UI/UX)          │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP/REST API
┌────────────────────▼────────────────────────────────────────┐
│                   API Layer                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │    FastAPI with Pydantic Validation & Schemas       │  │
│  │  (Request/Response handling, CORS, Error handling)   │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│              Service Layer (Business Logic)                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • DocumentProcessingService                        │  │
│  │  • UMLExtractionService                            │  │
│  │  • DiagramGenerationService                        │  │
│  │  • CorrectionService                               │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
┌───────▼──┐  ┌─────▼──┐  ┌─────▼──┐
│   NLP    │  │Generator│  │ Config │
│ Processing│  │  Layer  │  │  Mgmt  │
│  Module  │  │         │  │        │
└──────────┘  └─────────┘  └────────┘
```

## Architectural Layers

### 1. Frontend Layer (React.js)

**Components:**
- **Pages**: `HomePage`, `GalleryPage`
- **Components**: `DocumentUpload`, `DiagramViewer`, `Navigation`
- **Services**: API client, HTTP communication
- **State**: Zustand store for global state management
- **Styling**: Tailwind CSS for responsive UI

**Technology Stack:**
- React 18
- Vite (build tool)
- Zustand (state management)
- Axios (HTTP client)
- React Router (navigation)

**Key Features:**
- Responsive design
- Real-time feedback
- Component preview
- Download functionality

### 2. API Layer (FastAPI)

**Components:**
- **Routes**: Endpoint definitions in `app/routes/`
- **Models**: Pydantic schemas for validation
- **Middleware**: CORS, error handling
- **Documentation**: Auto-generated Swagger docs

**Technology Stack:**
- FastAPI framework
- Uvicorn ASGI server
- Pydantic for data validation
- Python multipart for file handling

**Endpoints:**
- Document upload
- Diagram generation
- Diagram retrieval
- Correction application

### 3. Service Layer (Business Logic)

**Components:**

#### DocumentProcessingService
- Handles document upload and storage
- Preprocessing of raw text
- Requirement extraction
- In-memory document management

#### UMLExtractionService
- NLP-based component identification
- Relationship extraction
- Confidence score calculation
- Entity linking

#### DiagramGenerationService
- Orchestrates the complete generation pipeline
- Calls extraction service
- Invokes diagram generators
- Manages processing time

#### CorrectionService
- Stores diagrams for reference
- Applies user corrections
- Updates confidence scores
- Manages diagram versions

### 4. NLP Processing Layer

**Components:**

#### NLPProcessor
- Handles spaCy and NLTK operations
- Text preprocessing
- Entity extraction
- Noun phrase extraction
- Verb identification
- Relationship pattern matching
- Confidence scoring

**Algorithms:**

1. **Preprocessing**
   - Whitespace normalization
   - Special character removal
   - Text standardization

2. **Entity Recognition**
   - Named Entity Recognition (NER)
   - Noun phrase chunking
   - Capitalization analysis

3. **Relationship Detection**
   - Regex-based pattern matching
   - Semantic keyword detection
   - Multiplicity inference

4. **Scoring**
   - Frequency analysis
   - Context relevance
   - Capitalization weight
   - Text source validation

### 5. Diagram Generation Layer

**Components:**

#### PlantUMLGenerator
- Converts UML components to PlantUML syntax
- Generates class diagrams
- Generates sequence diagrams
- SVG export support

#### XMLGenerator
- Generates XMI format (UML standard)
- Creates custom XML representation
- Preserves confidence scores
- Complete metadata storage

#### DiagramGeneratorFactory
- Factory pattern for generator instantiation
- Consistent interface

## Data Flow

### 1. Document Upload Flow

```
Frontend (Upload UI)
    ↓
    → POST /api/v1/documents/upload
    ↓
API Layer (Receives file)
    ↓
DocumentProcessingService (Store & Preprocess)
    ↓
NLPProcessor (Text Cleaning)
    ↓
Response with document_id
    ←
Frontend (Stores in state)
```

### 2. Diagram Generation Flow

```
Frontend (Generate button)
    ↓
    → POST /api/v1/diagrams/generate
    ↓
DiagramGenerationService
    ↓
    → DocumentProcessingService.get_document()
    ↓
    → UMLExtractionService.identify_components()
    ↓
NLPProcessor.identify_uml_components()
├─ Extract entities
├─ Calculate confidence
└─ Return components
    ↓
    → UMLExtractionService.identify_relationships()
    ↓
NLPProcessor.extract_relationships_patterns()
├─ Pattern matching
├─ Link components
└─ Return relationships
    ↓
    → PlantUMLGenerator.generate_class_diagram()
    ↓
    → XMLGenerator.generate_custom_xml()
    ↓
Response with diagrams + code
    ←
Frontend (Display & Download)
```

### 3. Correction Flow

```
Frontend (Edit & Save)
    ↓
    → POST /api/v1/diagrams/{id}/corrections
    ↓
CorrectionService
    ↓
    → Update diagram components/relationships
    ↓
    → Recalculate confidence scores
    ↓
Response with updated diagram
    ←
Frontend (Refresh display)
```

## Component Interactions

### Key Classes & Methods

#### UMLComponent
```python
class UMLComponent:
    - id: str
    - name: str
    - type: str  # Class, Interface, Enum
    - attributes: List[str]
    - methods: List[str]
    - confidence_score: float  # 0-1
    - source_text: str
```

#### UMLRelationship
```python
class UMLRelationship:
    - id: str
    - from_component: str
    - to_component: str
    - relationship_type: RelationshipType
    - multiplicity_from/to: str
    - confidence_score: float
```

#### UMLDiagram
```python
class UMLDiagram:
    - id: str
    - title: str
    - components: List[UMLComponent]
    - relationships: List[UMLRelationship]
    - overall_confidence: float
    - diagram_type: str
```

## State Management (Frontend)

**Zustand Store:**
```javascript
{
  documents: [],           // Uploaded documents
  diagrams: [],           // Generated diagrams
  currentDiagram: null,   // Active diagram
  loading: false,         // Loading state
  error: null,           // Error messages
  
  // Actions
  setDocuments(),
  addDocument(),
  setDiagrams(),
  addDiagram(),
  setCurrentDiagram(),
  setLoading(),
  setError()
}
```

## Error Handling

### Backend Error Strategy

1. **Validation Errors** (400)
   - Pydantic schema validation
   - File type/size checks
   - Input parameter validation

2. **Not Found Errors** (404)
   - Missing documents
   - Unavailable diagrams

3. **Server Errors** (500)
   - NLP processing failures
   - File read errors
   - Unexpected exceptions

### Frontend Error Handling

1. **API Errors**
   - Toast notifications
   - Error state management
   - User feedback

2. **User Feedback**
   - Success messages
   - Error messages
   - Processing feedback

## Scalability Considerations

### Current Implementation
- In-memory storage (single-process)
- Suitable for small-to-medium usage
- No persistent database

### Scalability Steps
1. Add database (PostgreSQL/MongoDB)
2. Implement caching (Redis)
3. Add job queue (Celery)
4. Deploy with load balancing (Nginx)
5. Containerization (Docker)
6. Orchestration (Kubernetes)

## Security Considerations

### Current Implementation
- No authentication/authorization
- No input sanitization beyond validation
- File uploads without virus scanning

### Production Improvements
1. JWT authentication
2. Role-based access control
3. Input sanitization
4. File virus scanning
5. Rate limiting
6. HTTPS/SSL
7. SQL injection prevention (ORM)

## Performance Considerations

### Optimization Strategies

1. **Frontend**
   - Code splitting
   - Lazy loading
   - Image optimization
   - Minification

2. **Backend**
   - spaCy model caching
   - Request batching
   - Async processing
   - Database indexing

3. **NLP Pipeline**
   - Model optimization
   - Batch processing
   - Result caching
   - Parallel processing

---

**Version**: 1.0.0  
**Last Updated**: February 23, 2026
