# Development Guidelines

## Code Standards

### Python Backend

#### Style Guide
- Follow PEP 8
- Use type hints
- Max line length: 100 characters
- Document all functions with docstrings

#### Structure
```python
# Imports
import os  # Standard library
import json
from typing import List, Optional

import numpy as np  # Third-party

from .models import UMLComponent  # Local imports
```

#### Naming Conventions
- Classes: `PascalCase`
- Functions/Methods: `snake_case`
- Constants: `UPPER_CASE`
- Private: `_leading_underscore`

#### Docstring Format
```python
def extract_components(text: str) -> List[UMLComponent]:
    """Extract UML components from SRS text.
    
    Args:
        text (str): Raw SRS document text.
        
    Returns:
        List[UMLComponent]: Identified UML components.
        
    Raises:
        ValueError: If text is empty.
    """
    pass
```

### React Frontend

#### Style Guide
- Use functional components
- Use hooks for state management
- Organize by feature/page
- Use meaningful variable names

#### Component Template
```javascript
import React, { useState } from 'react'
import { useStore } from './store'

export default function ComponentName({ prop1, prop2 }) {
  const [state, setState] = useState(null)
  const storeValue = useStore((s) => s.value)

  const handleAction = () => {
    // Implementation
  }

  return (
    <div className="component">
      {/* JSX */}
    </div>
  )
}
```

#### Naming Conventions
- Components: `PascalCase`
- Functions/hooks: `camelCase`
- Constants: `UPPER_CASE`
- CSS classes: `kebab-case`

---

## Project Structure Guidelines

### Backend New Module
```
backend/app/new_module/
├── __init__.py           # Export public API
├── module.py             # Main logic
├── utils.py              # Helper functions
└── tests/
    ├── __init__.py
    └── test_module.py
```

### Frontend New Component
```
frontend/src/components/
├── ComponentName.jsx     # Component file
└── componentName.module.css  # Scoped styles (optional)
```

---

## Testing

### Backend Testing

#### Unit Test Example
```python
import unittest
from app.nlp.processor import NLPProcessor

class TestNLPProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = NLPProcessor()
    
    def test_preprocess_document(self):
        text = "  Sample   text  "
        result = self.processor.preprocess_document(text)
        self.assertEqual(result, "Sample text")
    
    def test_extract_sentences(self):
        text = "Sentence one. Sentence two."
        result = self.processor.extract_sentences(text)
        self.assertEqual(len(result), 2)

if __name__ == '__main__':
    unittest.main()
```

#### Running Tests
```bash
cd backend
python run_tests.py
```

### Frontend Testing (Optional)

Add Jest + React Testing Library for component tests.

---

## Adding New Features

### Adding API Endpoint

1. **Define Model** (`backend/app/models/schemas.py`)
```python
class NewRequest(BaseModel):
    param1: str
    param2: int
```

2. **Implement Service** (`backend/app/services/`)
```python
class NewService:
    def process(self, request: NewRequest):
        # Implementation
        return result
```

3. **Create Route** (`backend/app/routes/`)
```python
@router.post("/endpoint")
async def new_endpoint(request: NewRequest):
    service = get_new_service()
    result = service.process(request)
    return result
```

4. **Test Endpoint**
```bash
curl -X POST "http://localhost:8000/api/v1/endpoint" \
  -H "Content-Type: application/json" \
  -d '{"param1": "value", "param2": 42}'
```

### Adding Frontend Component

1. **Create Component** (`frontend/src/components/`)
```javascript
export default function NewComponent() {
  return <div>Component</div>
}
```

2. **Add to Page** (`frontend/src/pages/`)
```javascript
import NewComponent from '../components/NewComponent'

export default function PageName() {
  return <NewComponent />
}
```

3. **Update Store** (if needed)
```javascript
export const useStore = create((set) => ({
  // Add new state
  newData: null,
  setNewData: (data) => set({ newData: data }),
}))
```

---

## Common Tasks

### Install Backend Package
```bash
pip install package_name
pip freeze > requirements.txt  # Update requirements
```

### Install Frontend Package
```bash
npm install package_name
```

### Build Frontend for Production
```bash
cd frontend
npm run build
# Output: dist/ directory
```

### Debug Backend
```bash
# Edit main.py
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        reload=True,  # Auto-reload on changes
        log_level="debug"
    )
```

### View API Documentation
```
Frontend: http://localhost:8000/api/docs
Backend ReDoc: http://localhost:8000/api/redoc
```

---

## Performance Tips

### Backend Optimization
1. Cache spaCy model after first load
2. Use generator for large document processing
3. Implement request batching
4. Add database indexing
5. Use async/await for I/O operations

### Frontend Optimization
1. Lazy load pages with React.lazy()
2. Memoize expensive components
3. Use React.memo() for pure components
4. Optimize bundle with code splitting
5. Cache API responses when possible

---

## Dependency Management

### Backend Dependencies
- **Core**: fastapi, uvicorn, pydantic
- **NLP**: spacy, nltk, langchain
- **File Handling**: python-docx, PyPDF2
- **HTTP**: requests
- **Testing**: unittest (built-in)

### Frontend Dependencies
- **Core**: react, react-dom, react-router-dom
- **State**: zustand
- **HTTP**: axios
- **UI**: tailwindcss, lucide-react
- **Utilities**: react-dropzone, react-hot-toast

---

## Version Control

### Commit Message Format
```
type(scope): subject

body

footer
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style
- `refactor`: Code refactoring
- `test`: Tests
- `chore`: Maintenance

**Example:**
```
feat(nlp): add relationship detection

Implement regex-based relationship pattern matching
for association, aggregation, and inheritance types.

Fixes #42
```

### Branch Naming
- `feature/component-name`
- `fix/bug-description`
- `docs/documentation-update`

---

## Documentation

### Code Comments
- Use meaningful variable names (prefer over comments)
- Only comment "why", not "what"
- Keep comments updated with code

### Function Documentation
```python
def function_name(param1: str) -> bool:
    """One-line description.
    
    Longer description if needed.
    
    Args:
        param1: Parameter description.
        
    Returns:
        Description of return value.
        
    Raises:
        ExceptionType: When this exception occurs.
    """
```

### README Usage
- Maintain current documentation
- Add examples for new features
- Document breaking changes
- Include troubleshooting section

---

## Deployment Checklist

Before deploying to production:

- [ ] All tests passing
- [ ] No console errors/warnings
- [ ] Environment variables configured
- [ ] CORS settings updated
- [ ] API documentation reviewed
- [ ] Database migrations completed
- [ ] SSL/HTTPS enabled
- [ ] Rate limiting configured
- [ ] Logging configured
- [ ] Backup system ready
- [ ] Monitoring enabled
- [ ] Load testing completed

---

## Useful Resources

### Documentation
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)
- [spaCy Docs](https://spacy.io/)
- [Pydantic Docs](https://docs.pydantic.dev/)

### Tools
- [Postman](https://www.postman.com/) - API testing
- [GitHub](https://github.com/) - Version control
- [Docker](https://www.docker.com/) - Containerization
- [AWS](https://aws.amazon.com/) - Cloud deployment

### Learning
- FastAPI Tutorial
- React Hooks Guide
- spaCy NLP Course
- PlantUML Documentation

---

## Getting Help

### Debugging Steps
1. Read error message carefully
2. Check browser/server console
3. Verify environment configuration
4. Review recent changes
5. Search GitHub issues
6. Ask in project discussions

### Reporting Issues
Include:
- Error message/screenshot
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details
- Relevant code snippets

---

**Version**: 1.0.0  
**Last Updated**: February 23, 2026
