# API Reference

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication
Currently no authentication. Add JWT/OAuth in production.

## Response Format
All responses are JSON format.

### Success Response
```json
{
  "status": "success",
  "data": { ... },
  "message": "Operation completed"
}
```

### Error Response
```json
{
  "status": "error",
  "detail": "Error message",
  "code": 400
}
```

---

## Endpoints

### 1. Health Check

**GET** `/health`

Check application health and version.

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2024-01-15T10:30:00"
}
```

---

### 2. Upload Document

**POST** `/documents/upload`

Upload an SRS document for processing.

**Request:**
- Content-Type: `multipart/form-data`
- Field: `file` (required)
  - Accepted types: `.pdf`, `.docx`, `.txt`, `.doc`
  - Max size: 10MB

**Example:**
```bash
curl -X POST "http://localhost:8000/api/v1/documents/upload" \
  -F "file=@requirements.pdf"
```

**Response:**
```json
{
  "status": "success",
  "document_id": "550e8400-e29b-41d4-a716-446655440000",
  "filename": "requirements.pdf",
  "message": "Document uploaded successfully"
}
```

**Errors:**
- `413`: File too large
- `400`: Invalid file type
- `500`: Server error

---

### 3. Generate Diagrams

**POST** `/diagrams/generate`

Generate UML diagrams from an uploaded document.

**Request Body:**
```json
{
  "document_id": "550e8400-e29b-41d4-a716-446655440000",
  "diagram_types": ["class_diagram"],
  "include_confidence_scores": true,
  "min_confidence_threshold": 0.5
}
```

**Parameters:**
- `document_id` (string, required): ID from upload response
- `diagram_types` (array, optional): Types of diagrams to generate
  - Valid values: `["class_diagram", "sequence_diagram"]`
  - Default: `["class_diagram"]`
- `include_confidence_scores` (boolean, optional): Include confidence scores
  - Default: `true`
- `min_confidence_threshold` (number, optional): Minimum confidence (0-1)
  - Default: `0.5`

**Response:**
```json
{
  "request_id": "550e8400-e29b-41d4-a716-446655440001",
  "document_id": "550e8400-e29b-41d4-a716-446655440000",
  "diagrams": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440002",
      "title": "Generated UML Diagram",
      "components": [
        {
          "id": "comp_1",
          "name": "Customer",
          "type": "Class",
          "attributes": ["id", "name", "email"],
          "methods": ["getOrders"],
          "confidence_score": 0.92
        }
      ],
      "relationships": [
        {
          "id": "rel_1",
          "from_component": "comp_1",
          "to_component": "comp_2",
          "relationship_type": "association",
          "confidence_score": 0.85
        }
      ],
      "overall_confidence": 0.88,
      "diagram_type": "class_diagram"
    }
  ],
  "plantuml_code": {
    "class_diagram": "@startuml\n..."
  },
  "xml_output": {
    "class_diagram": "<uml_diagram>...</uml_diagram>"
  },
  "processing_time_ms": 1234.5,
  "status": "success"
}
```

**Errors:**
- `404`: Document not found
- `500`: Generation failed

---

### 4. Get Diagram

**GET** `/diagrams/{diagram_id}`

Retrieve a previously generated diagram.

**Parameters:**
- `diagram_id` (string, required): ID from generation response

**Response:**
```json
{
  "status": "success",
  "diagram": { ... },
  "message": "Diagram retrieved successfully"
}
```

**Errors:**
- `404`: Diagram not found
- `500`: Retrieval failed

---

### 5. Get PlantUML Code

**GET** `/diagrams/{diagram_id}/plantuml/{diagram_type}`

Get PlantUML code for a diagram.

**Parameters:**
- `diagram_id` (string, required): Diagram ID
- `diagram_type` (string, optional): Type of diagram
  - Default: `class_diagram`

**Response:**
```json
{
  "status": "success",
  "diagram_id": "550e8400-e29b-41d4-a716-446655440002",
  "diagram_type": "class_diagram",
  "plantuml_code": "@startuml\nclass Customer {\n  id: String\n  name: String\n  getOrders()\n}\n@enduml",
  "message": "PlantUML code retrieved successfully"
}
```

---

### 6. Get XML Representation

**GET** `/diagrams/{diagram_id}/xml/{diagram_type}`

Get XML representation of a diagram.

**Parameters:**
- `diagram_id` (string, required): Diagram ID
- `diagram_type` (string, optional): Type of diagram
  - Default: `class_diagram`

**Response:**
```json
{
  "status": "success",
  "diagram_id": "550e8400-e29b-41d4-a716-446655440002",
  "diagram_type": "class_diagram",
  "xml_code": "<uml_diagram>...</uml_diagram>",
  "message": "XML code retrieved successfully"
}
```

---

### 7. Apply Correction

**POST** `/diagrams/{diagram_id}/corrections`

Apply human-in-the-loop correction to a diagram.

**Request Body:**
```json
{
  "diagram_id": "550e8400-e29b-41d4-a716-446655440002",
  "component_id": "comp_1",
  "relationship_id": null,
  "correction_type": "modify",
  "corrected_data": {
    "name": "UpdatedCustomer",
    "attributes": ["id", "name", "email", "phone"],
    "methods": ["getOrders", "updateProfile"]
  },
  "feedback": "Added phone attribute and updateProfile method"
}
```

**Parameters:**
- `diagram_id` (string, required): Diagram ID
- `component_id` (string, optional): Component to correct
- `relationship_id` (string, optional): Relationship to correct
- `correction_type` (string, required): Type of correction
  - Values: `"add"`, `"remove"`, `"modify"`
- `corrected_data` (object, required): Correction data
- `feedback` (string, optional): User feedback

**Response:**
```json
{
  "success": true,
  "message": "Correction applied successfully",
  "updated_diagram": { ... },
  "updated_confidence_score": 0.91
}
```

**Errors:**
- `404`: Diagram not found
- `400`: Invalid correction type
- `500`: Correction failed

---

## Data Models

### UMLComponent
```json
{
  "id": "comp_1",
  "name": "Customer",
  "type": "Class",
  "description": "Represents a system customer",
  "attributes": ["id", "name", "email"],
  "methods": ["getOrders", "updateProfile"],
  "confidence_score": 0.92,
  "source_text": "The Customer class represents..."
}
```

### UMLRelationship
```json
{
  "id": "rel_1",
  "from_component": "comp_1",
  "to_component": "comp_2",
  "relationship_type": "association",
  "multiplicity_from": "1",
  "multiplicity_to": "*",
  "confidence_score": 0.85,
  "source_text": "Customer has multiple Orders"
}
```

### RelationshipType Enum
- `association` - General relationship
- `aggregation` - Weak containment
- `composition` - Strong containment
- `inheritance` - Class inheritance
- `implementation` - Interface implementation
- `dependency` - Usage dependency

---

## Rate Limiting

Currently no rate limiting. Add in production:
- 100 requests per minute per IP
- 10 diagram generations per hour per user

---

## Errors

### Common Error Codes

| Code | Meaning |
|------|---------|
| 400 | Bad Request - Invalid input |
| 404 | Not Found - Resource doesn't exist |
| 413 | Payload Too Large - File exceeds limit |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Error Response Format
```json
{
  "status": "error",
  "detail": "Document not found"
}
```

---

## Examples

### Complete Workflow Example

1. **Upload Document**
```bash
curl -X POST "http://localhost:8000/api/v1/documents/upload" \
  -F "file=@requirements.txt" \
  | jq .document_id
# Output: "550e8400-e29b-41d4-a716-446655440000"
```

2. **Generate Diagrams**
```bash
curl -X POST "http://localhost:8000/api/v1/diagrams/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "document_id": "550e8400-e29b-41d4-a716-446655440000",
    "diagram_types": ["class_diagram"],
    "min_confidence_threshold": 0.5
  }' \
  | jq .diagrams[0].id
# Output: "550e8400-e29b-41d4-a716-446655440002"
```

3. **Get PlantUML**
```bash
curl -X GET "http://localhost:8000/api/v1/diagrams/550e8400-e29b-41d4-a716-446655440002/plantuml/class_diagram"
```

4. **Apply Correction**
```bash
curl -X POST "http://localhost:8000/api/v1/diagrams/550e8400-e29b-41d4-a716-446655440002/corrections" \
  -H "Content-Type: application/json" \
  -d '{
    "component_id": "comp_1",
    "correction_type": "modify",
    "corrected_data": {
      "name": "UpdatedCustomer"
    }
  }'
```

---

**Version**: 1.0.0  
**Last Updated**: February 23, 2026
