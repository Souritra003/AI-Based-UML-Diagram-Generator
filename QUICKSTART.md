# Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### 1. Install Dependencies

**Backend:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

**Frontend:**
```bash
cd frontend
npm install
```

### 2. Configure Environment

**Backend** - Create `backend/.env`:
```
DEBUG=True
SPACY_MODEL=en_core_web_sm
```

**Frontend** - Create `frontend/.env`:
```
VITE_API_URL=http://localhost:8000/api/v1
```

### 3. Run Applications

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### 4. Test the Application

1. Open browser: `http://localhost:3000` or `http://localhost:5173`
2. Upload the sample SRS: `SAMPLE_SRS.txt`
3. Click "Generate Diagrams"
4. View results in Gallery

## 📖 Key Workflows

### Upload & Generate
1. Drag and drop SRS document
2. Select document from list
3. Click "Generate Diagrams"
4. View instant results

### View Diagrams
1. Go to Gallery page
2. Select diagram from sidebar
3. View components, relationships, PlantUML, XML
4. Download files

### Apply Corrections
1. Open diagram in viewer
2. Click Edit button
3. Modify components or relationships
4. Save changes

## 🧪 Sample Data

Use `SAMPLE_SRS.txt` for testing. This contains:
- Student Management System
- Course Management
- Assignment Handling
- Multiple relationships

## 📚 API Examples

### Upload Document
```bash
curl -X POST "http://localhost:8000/api/v1/documents/upload" \
  -F "file=@SAMPLE_SRS.txt"
```

### Generate Diagrams
```bash
curl -X POST "http://localhost:8000/api/v1/diagrams/generate" \
  -H "Content-Type: application/json" \
  -d '{"document_id":"<YOUR_DOC_ID>"}'
```

## 🛠️ Troubleshooting

### spaCy Model Issues
```bash
python -m spacy download en_core_web_sm
```

### Port Already in Use
- Backend: Change port in `main.py` from 8000 to another port
- Frontend: Vite will auto-select next available port

### CORS Errors
Ensure `frontend/.env` has correct API URL

### API Connection Failed
- Verify backend is running on `http://localhost:8000`
- Check CORS settings in `backend/app/core/config.py`

## 📖 Documentation

- **README.md** - Full project documentation
- **API.md** - Detailed API reference
- **ARCHITECTURE.md** - System architecture explanation
- **DEVELOPMENT.md** - Development guidelines
