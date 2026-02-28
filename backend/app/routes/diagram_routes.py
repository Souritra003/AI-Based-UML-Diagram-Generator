"""API routes for document upload and diagram generation."""

from fastapi import APIRouter, UploadFile, File, HTTPException, BackgroundTasks
from typing import List
import io
from datetime import datetime

from ..models.schemas import (
    DiagramGenerationRequest, DiagramGenerationResponse,
    CorrectionRequest, CorrectionResponse, HealthResponse
)
from ..services.uml_service import (
    get_document_service, get_diagram_service, get_correction_service
)
from ..core.config import settings

router = APIRouter(prefix="/api/v1", tags=["diagram"])


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        version=settings.PROJECT_VERSION,
        timestamp=datetime.now().isoformat()
    )


@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload SRS document for processing."""
    try:
        # Read file content
        content = await file.read()
        
        # Check file size
        if len(content) > settings.MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail=f"File size exceeds maximum of {settings.MAX_FILE_SIZE} bytes"
            )
        
        # Decode content
        try:
            text_content = content.decode('utf-8')
        except UnicodeDecodeError:
            # Try different encoding
            text_content = content.decode('latin-1')
        
        # Store document
        doc_service = get_document_service()
        document = doc_service.upload_document(
            filename=file.filename,
            content=text_content,
            file_type=file.content_type
        )
        
        return {
            "status": "success",
            "document_id": document.id,
            "filename": document.filename,
            "message": "Document uploaded successfully"
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error uploading document: {str(e)}"
        )


@router.post("/diagrams/generate", response_model=DiagramGenerationResponse)
async def generate_diagrams(request: DiagramGenerationRequest):
    """Generate UML diagrams from uploaded document."""
    try:
        # Get document
        doc_service = get_document_service()
        document = doc_service.get_document(request.document_id)
        
        if not document:
            raise HTTPException(
                status_code=404,
                detail=f"Document {request.document_id} not found"
            )
        
        # Generate diagrams
        diagram_service = get_diagram_service()
        response = diagram_service.process_request(request, document.content)
        
        # Store diagrams for correction later
        correction_service = get_correction_service()
        for diagram in response.diagrams:
            correction_service.store_diagram(diagram)
        
        return response
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating diagrams: {str(e)}"
        )


@router.post("/diagrams/{diagram_id}/corrections", response_model=CorrectionResponse)
async def apply_correction(diagram_id: str, request: CorrectionRequest):
    """Apply human-in-the-loop correction to diagram."""
    try:
        correction_service = get_correction_service()
        
        updated_diagram = correction_service.apply_correction(
            diagram_id=diagram_id,
            component_id=request.component_id,
            relationship_id=request.relationship_id,
            correction_type=request.correction_type,
            corrected_data=request.corrected_data
        )
        
        if not updated_diagram:
            raise HTTPException(
                status_code=404,
                detail=f"Diagram {diagram_id} not found"
            )
        
        return CorrectionResponse(
            success=True,
            message="Correction applied successfully",
            updated_diagram=updated_diagram
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error applying correction: {str(e)}"
        )


@router.get("/diagrams/{diagram_id}")
async def get_diagram(diagram_id: str):
    """Retrieve generated diagram."""
    try:
        correction_service = get_correction_service()
        diagram = correction_service.diagrams.get(diagram_id)
        
        if not diagram:
            raise HTTPException(
                status_code=404,
                detail=f"Diagram {diagram_id} not found"
            )
        
        return {
            "status": "success",
            "diagram": diagram.model_dump(),
            "message": "Diagram retrieved successfully"
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving diagram: {str(e)}"
        )


@router.get("/diagrams/{diagram_id}/plantuml/{diagram_type}")
async def get_plantuml(diagram_id: str, diagram_type: str = "class_diagram"):
    """Get PlantUML code for diagram."""
    try:
        # This would need to store and retrieve PlantUML code
        # For now, return a placeholder
        return {
            "status": "success",
            "diagram_id": diagram_id,
            "diagram_type": diagram_type,
            "plantuml_code": "@startuml\n'Diagram code here\n@enduml",
            "message": "PlantUML code retrieved successfully"
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving PlantUML code: {str(e)}"
        )


@router.get("/diagrams/{diagram_id}/xml/{diagram_type}")
async def get_xml(diagram_id: str, diagram_type: str = "class_diagram"):
    """Get XML representation of diagram."""
    try:
        # This would need to store and retrieve XML code
        # For now, return a placeholder
        return {
            "status": "success",
            "diagram_id": diagram_id,
            "diagram_type": diagram_type,
            "xml_code": "<uml_diagram><!-- Diagram content --></uml_diagram>",
            "message": "XML code retrieved successfully"
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving XML code: {str(e)}"
        )
