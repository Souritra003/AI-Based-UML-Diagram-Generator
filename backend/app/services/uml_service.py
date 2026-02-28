"""Service layer for UML diagram generation orchestration."""

import uuid
from typing import List, Dict, Optional, Tuple
from datetime import datetime
from pathlib import Path

from ..models.schemas import (
    UMLComponent, UMLRelationship, UMLDiagram, SRSDocument,
    DiagramGenerationRequest, DiagramGenerationResponse, RelationshipType
)
from ..nlp.processor import get_nlp_processor
from ..generators.diagram_generators import PlantUMLGenerator, XMLGenerator
from ..core.config import settings


class DocumentProcessingService:
    """Service for preprocessing and processing SRS documents."""
    
    def __init__(self):
        self.nlp_processor = get_nlp_processor(settings.SPACY_MODEL)
        self.documents = {}  # In-memory storage (use database in production)
    
    def upload_document(self, filename: str, content: str, file_type: str) -> SRSDocument:
        """Store uploaded document."""
        doc_id = str(uuid.uuid4())
        
        # Preprocess content
        preprocessed_content = self.nlp_processor.preprocess_document(content)
        
        document = SRSDocument(
            id=doc_id,
            filename=filename,
            file_type=file_type,
            content=preprocessed_content,
            upload_time=datetime.now().isoformat(),
            status="processed"
        )
        
        self.documents[doc_id] = document
        return document
    
    def get_document(self, doc_id: str) -> Optional[SRSDocument]:
        """Retrieve stored document."""
        return self.documents.get(doc_id)
    
    def extract_requirements(self, content: str) -> List[str]:
        """Extract individual requirements from document."""
        sentences = self.nlp_processor.extract_sentences(content)
        # Filter longer sentences that look like requirements
        requirements = [s for s in sentences if len(s.split()) > 5]
        return requirements


class UMLExtractionService:
    """Service for extracting UML components and relationships."""
    
    def __init__(self):
        self.nlp_processor = get_nlp_processor(settings.SPACY_MODEL)
    
    def identify_components(self, text: str) -> List[UMLComponent]:
        """Identify UML components from text."""
        raw_components = self.nlp_processor.identify_uml_components(text)
        
        components = []
        for comp in raw_components:
            if comp['confidence'] >= settings.MIN_CONFIDENCE_THRESHOLD:
                component = UMLComponent(
                    id=str(uuid.uuid4()),
                    name=comp['name'],
                    type=comp['type'],
                    attributes=comp.get('attributes', []),
                    methods=comp.get('methods', []),
                    confidence_score=comp['confidence'],
                    source_text=text[:100] + "..."
                )
                components.append(component)
        
        return components
    
    def identify_relationships(self, text: str, components: List[UMLComponent]) -> List[UMLRelationship]:
        """Identify relationships between components."""
        component_names = {c.name: c.id for c in components}
        raw_relationships = self.nlp_processor.extract_relationships_patterns(text)
        
        relationships = []
        for rel in raw_relationships:
            from_name = rel['from'].strip()
            to_name = rel['to'].strip()
            
            # Match component names (case-insensitive)
            from_id = next(
                (comp_id for comp_name, comp_id in component_names.items() 
                 if comp_name.lower() == from_name.lower()),
                None
            )
            to_id = next(
                (comp_id for comp_name, comp_id in component_names.items() 
                 if comp_name.lower() == to_name.lower()),
                None
            )
            
            if from_id and to_id:
                relationship = UMLRelationship(
                    id=str(uuid.uuid4()),
                    from_component=from_id,
                    to_component=to_id,
                    relationship_type=RelationshipType(rel['type']),
                    confidence_score=0.7,  # Default confidence
                    source_text=rel['context']
                )
                relationships.append(relationship)
        
        return relationships
    
    def calculate_diagram_confidence(self, components: List[UMLComponent], 
                                    relationships: List[UMLRelationship]) -> float:
        """Calculate overall diagram confidence score."""
        if not components:
            return 0.0
        
        comp_avg = sum(c.confidence_score for c in components) / len(components)
        
        if relationships:
            rel_avg = sum(r.confidence_score for r in relationships) / len(relationships)
            overall = (comp_avg * 0.7) + (rel_avg * 0.3)
        else:
            overall = comp_avg * 0.7
        
        return min(1.0, overall)


class DiagramGenerationService:
    """Service for generating UML diagrams in various formats."""
    
    def __init__(self):
        self.extraction_service = UMLExtractionService()
    
    def generate_diagrams(self, document_content: str, 
                         diagram_types: List[str] = None) -> Tuple[Dict, Dict, List[UMLComponent], List[UMLRelationship]]:
        """Generate diagrams in multiple formats."""
        if diagram_types is None:
            diagram_types = ["class_diagram"]
        
        # Extract UML components
        components = self.extraction_service.identify_components(document_content)
        
        # Extract relationships
        relationships = self.extraction_service.identify_relationships(document_content, components)
        
        # Create diagram object
        overall_confidence = self.extraction_service.calculate_diagram_confidence(
            components, relationships
        )
        
        diagram = UMLDiagram(
            id=str(uuid.uuid4()),
            title="Generated UML Diagram",
            components=components,
            relationships=relationships,
            overall_confidence=overall_confidence,
            diagram_type=diagram_types[0] if diagram_types else "class_diagram"
        )
        
        # Generate outputs
        plantuml_code = {}
        xml_output = {}
        
        for diagram_type in diagram_types:
            if diagram_type == "class_diagram":
                plantuml_code[diagram_type] = PlantUMLGenerator.generate_class_diagram(diagram)
            elif diagram_type == "sequence_diagram":
                plantuml_code[diagram_type] = PlantUMLGenerator.generate_sequence_diagram(
                    components, []
                )
            
            xml_output[diagram_type] = XMLGenerator.generate_custom_xml(diagram)
        
        return plantuml_code, xml_output, components, relationships
    
    def process_request(self, request: DiagramGenerationRequest, 
                       document_content: str) -> DiagramGenerationResponse:
        """Process diagram generation request."""
        import time
        start_time = time.time()
        
        plantuml_code, xml_output, components, relationships = self.generate_diagrams(
            document_content,
            request.diagram_types
        )
        
        overall_confidence = sum(c.confidence_score for c in components) / len(components) if components else 0
        
        diagram = UMLDiagram(
            id=str(uuid.uuid4()),
            title="Generated UML Diagram",
            components=components,
            relationships=relationships,
            overall_confidence=overall_confidence,
            diagram_type=request.diagram_types[0] if request.diagram_types else "class_diagram"
        )
        
        processing_time = (time.time() - start_time) * 1000
        
        response = DiagramGenerationResponse(
            request_id=str(uuid.uuid4()),
            document_id=request.document_id,
            diagrams=[diagram],
            plantuml_code=plantuml_code,
            xml_output=xml_output,
            processing_time_ms=processing_time,
            status="success"
        )
        
        return response


class CorrectionService:
    """Service for handling human-in-the-loop corrections."""
    
    def __init__(self):
        self.diagrams = {}  # In-memory storage
    
    def store_diagram(self, diagram: UMLDiagram):
        """Store diagram for later reference."""
        self.diagrams[diagram.id] = diagram
    
    def apply_correction(self, diagram_id: str, component_id: str = None,
                        relationship_id: str = None, correction_type: str = None,
                        corrected_data: Dict = None) -> Optional[UMLDiagram]:
        """Apply corrections to diagram."""
        diagram = self.diagrams.get(diagram_id)
        if not diagram:
            return None
        
        if component_id and correction_type == "remove":
            diagram.components = [c for c in diagram.components if c.id != component_id]
        
        elif component_id and correction_type == "modify":
            for comp in diagram.components:
                if comp.id == component_id:
                    if 'name' in corrected_data:
                        comp.name = corrected_data['name']
                    if 'attributes' in corrected_data:
                        comp.attributes = corrected_data['attributes']
                    if 'methods' in corrected_data:
                        comp.methods = corrected_data['methods']
                    break
        
        elif relationship_id and correction_type == "remove":
            diagram.relationships = [r for r in diagram.relationships if r.id != relationship_id]
        
        return diagram


# Singleton instances
_doc_service = None
_extraction_service = None
_diagram_service = None
_correction_service = None


def get_document_service() -> DocumentProcessingService:
    global _doc_service
    if _doc_service is None:
        _doc_service = DocumentProcessingService()
    return _doc_service


def get_extraction_service() -> UMLExtractionService:
    global _extraction_service
    if _extraction_service is None:
        _extraction_service = UMLExtractionService()
    return _extraction_service


def get_diagram_service() -> DiagramGenerationService:
    global _diagram_service
    if _diagram_service is None:
        _diagram_service = DiagramGenerationService()
    return _diagram_service


def get_correction_service() -> CorrectionService:
    global _correction_service
    if _correction_service is None:
        _correction_service = CorrectionService()
    return _correction_service
