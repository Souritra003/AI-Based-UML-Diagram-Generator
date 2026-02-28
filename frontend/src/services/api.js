import axios from 'axios'

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const apiClient = {
  // Health check
  health: () => api.get('/health'),
  
  // Documents
  uploadDocument: (file) => {
    const formData = new FormData()
    formData.append('file', file)
    return api.post('/documents/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
  },
  
  // Diagram generation
  generateDiagrams: (documentId, diagramTypes = ['class_diagram']) =>
    api.post('/diagrams/generate', {
      document_id: documentId,
      diagram_types: diagramTypes,
      include_confidence_scores: true,
      min_confidence_threshold: 0.5,
    }),
  
  getDiagram: (diagramId) => api.get(`/diagrams/${diagramId}`),
  
  getPlantUML: (diagramId, type = 'class_diagram') =>
    api.get(`/diagrams/${diagramId}/plantuml/${type}`),
  
  getXML: (diagramId, type = 'class_diagram') =>
    api.get(`/diagrams/${diagramId}/xml/${type}`),
  
  // Corrections
  applyCorrection: (diagramId, correction) =>
    api.post(`/diagrams/${diagramId}/corrections`, correction),
}

export default api
