"""Services module initialization."""
from .uml_service import (
    DocumentProcessingService, UMLExtractionService,
    DiagramGenerationService, CorrectionService,
    get_document_service, get_extraction_service,
    get_diagram_service, get_correction_service
)

__all__ = [
    "DocumentProcessingService", "UMLExtractionService",
    "DiagramGenerationService", "CorrectionService",
    "get_document_service", "get_extraction_service",
    "get_diagram_service", "get_correction_service"
]
