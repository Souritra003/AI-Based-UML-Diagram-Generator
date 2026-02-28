"""Pydantic models for request/response schemas."""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum


class RelationshipType(str, Enum):
    """UML relationship types."""
    ASSOCIATION = "association"
    AGGREGATION = "aggregation"
    COMPOSITION = "composition"
    INHERITANCE = "inheritance"
    IMPLEMENTATION = "implementation"
    DEPENDENCY = "dependency"


class UMLComponent(BaseModel):
    """Represents a UML component identified from SRS."""
    id: str
    name: str
    type: str  # Class, Interface, Enum, etc.
    description: Optional[str] = None
    attributes: List[str] = []
    methods: List[str] = []
    confidence_score: float = Field(ge=0, le=1)
    source_text: Optional[str] = None


class UMLRelationship(BaseModel):
    """Represents a relationship between UML components."""
    id: str
    from_component: str
    to_component: str
    relationship_type: RelationshipType
    multiplicity_from: Optional[str] = None
    multiplicity_to: Optional[str] = None
    confidence_score: float = Field(ge=0, le=1)
    source_text: Optional[str] = None


class UMLDiagram(BaseModel):
    """Represents a complete UML diagram."""
    id: str
    title: str
    components: List[UMLComponent]
    relationships: List[UMLRelationship]
    overall_confidence: float = Field(ge=0, le=1)
    diagram_type: str = "class_diagram"  # class_diagram, sequence_diagram, etc.


class SRSDocument(BaseModel):
    """Represents an uploaded SRS document."""
    id: str
    filename: str
    file_type: str
    content: str
    upload_time: str
    status: str = "processed"


class DiagramGenerationRequest(BaseModel):
    """Request to generate UML diagrams from SRS."""
    document_id: str
    diagram_types: List[str] = ["class_diagram"]
    include_confidence_scores: bool = True
    min_confidence_threshold: float = 0.5


class DiagramGenerationResponse(BaseModel):
    """Response containing generated UML diagrams."""
    request_id: str
    document_id: str
    diagrams: List[UMLDiagram]
    plantuml_code: Dict[str, str]  # diagram_type -> plantuml string
    xml_output: Dict[str, str]  # diagram_type -> xml string
    processing_time_ms: float
    status: str = "success"
    message: Optional[str] = None


class CorrectionRequest(BaseModel):
    """Request for human-in-the-loop correction."""
    diagram_id: str
    component_id: Optional[str] = None
    relationship_id: Optional[str] = None
    correction_type: str  # add, remove, modify
    corrected_data: Dict[str, Any]
    feedback: Optional[str] = None


class CorrectionResponse(BaseModel):
    """Response to correction request."""
    success: bool
    message: str
    updated_diagram: Optional[UMLDiagram] = None
    updated_confidence_score: Optional[float] = None


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    version: str
    timestamp: str
