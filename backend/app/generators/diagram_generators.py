"""UML Diagram generators for PlantUML and XML formats."""

from typing import List, Dict, Optional
from ..models.schemas import UMLComponent, UMLRelationship, UMLDiagram, RelationshipType
import xml.etree.ElementTree as ET
from xml.dom import minidom
import base64
import requests


class PlantUMLGenerator:
    """Generate PlantUML code from UML components and relationships."""
    
    @staticmethod
    def generate_class_diagram(diagram: UMLDiagram) -> str:
        """Generate PlantUML class diagram."""
        lines = ["@startuml", "skinparam backgroundColor #FEFEFE"]
        
        # Add classes
        for component in diagram.components:
            lines.append(f"class {PlantUMLGenerator._sanitize_name(component.name)} {{")
            
            # Add attributes
            if component.attributes:
                for attr in component.attributes:
                    lines.append(f"  {attr}")
            
            # Add methods
            if component.methods:
                for method in component.methods:
                    lines.append(f"  {method}()")
            
            lines.append("}")
        
        # Add relationships
        for rel in diagram.relationships:
            from_name = PlantUMLGenerator._sanitize_name(rel.from_component)
            to_name = PlantUMLGenerator._sanitize_name(rel.to_component)
            
            arrow = PlantUMLGenerator._get_arrow(rel.relationship_type)
            multiplicity = ""
            
            if rel.multiplicity_from or rel.multiplicity_to:
                mult_from = rel.multiplicity_from or ""
                mult_to = rel.multiplicity_to or ""
                multiplicity = f' "{mult_from}" -- "{mult_to}"'
            
            lines.append(f"{from_name} {arrow} {to_name}{multiplicity}")
        
        lines.append("@enduml")
        return "\n".join(lines)
    
    @staticmethod
    def generate_sequence_diagram(components: List[UMLComponent], 
                                 interactions: List[Dict]) -> str:
        """Generate PlantUML sequence diagram."""
        lines = ["@startuml", "skinparam backgroundColor #FEFEFE"]
        
        # Add participants
        for component in components:
            lines.append(f"participant {PlantUMLGenerator._sanitize_name(component.name)}")
        
        # Add interactions (simplified)
        lines.append("Note over of Note: Interactions")
        
        lines.append("@enduml")
        return "\n".join(lines)
    
    @staticmethod
    def _sanitize_name(name: str) -> str:
        """Sanitize names for PlantUML."""
        return name.replace(" ", "_").replace("-", "_").replace(".", "_")
    
    @staticmethod
    def _get_arrow(rel_type: RelationshipType) -> str:
        """Get PlantUML arrow for relationship type."""
        arrows = {
            RelationshipType.INHERITANCE: "<|--",
            RelationshipType.IMPLEMENTATION: "<|..",
            RelationshipType.AGGREGATION: "o--",
            RelationshipType.COMPOSITION: "*--",
            RelationshipType.ASSOCIATION: "--",
            RelationshipType.DEPENDENCY: "..>",
        }
        return arrows.get(rel_type, "--")
    
    @staticmethod
    def generate_svg(plantuml_code: str) -> Optional[str]:
        """Convert PlantUML code to SVG using PlantUML server."""
        try:
            # URL-encode PlantUML code
            encoded = (
                plantuml_code.encode('utf-8')
            )
            
            # Use PlantUML online renderer (for demonstration)
            # In production, use local PlantUML server
            endpoint = "http://www.plantuml.com/plantuml/svg/"
            
            # For now, return encoded string (implementation would require running PlantUML)
            return None  # SVG generation requires PlantUML installation
        except Exception as e:
            print(f"Error generating SVG: {e}")
            return None


class XMLGenerator:
    """Generate XML representation of UML diagrams."""
    
    @staticmethod
    def generate_xmi(diagram: UMLDiagram) -> str:
        """Generate XMI (XML Metadata Interchange) format for UML diagram."""
        root = ET.Element("xmi:XMI")
        root.set("xmi:version", "2.1")
        root.set("xmlns:xmi", "http://www.omg.org/XMI")
        root.set("xmlns:uml", "http://www.omg.org/uml/3.0.0")
        
        # Create model
        model = ET.SubElement(root, "uml:Model")
        model.set("xmi:id", diagram.id)
        model.set("name", diagram.title)
        
        # Add package for classes
        package = ET.SubElement(model, "packagedElement")
        package.set("xmi:type", "uml:Package")
        package.set("xmi:id", f"pkg_{diagram.id}")
        package.set("name", "Classes")
        
        # Add components as classes
        for component in diagram.components:
            cls = ET.SubElement(package, "packagedElement")
            cls.set("xmi:type", "uml:Class")
            cls.set("xmi:id", component.id)
            cls.set("name", component.name)
            cls.set("isAbstract", "false")
            
            # Add attributes
            for idx, attr in enumerate(component.attributes):
                attr_elem = ET.SubElement(cls, "ownedAttribute")
                attr_elem.set("xmi:id", f"{component.id}_attr_{idx}")
                attr_elem.set("name", attr)
                attr_elem.set("type", "String")
            
            # Add methods (operations)
            for idx, method in enumerate(component.methods):
                op = ET.SubElement(cls, "ownedOperation")
                op.set("xmi:id", f"{component.id}_op_{idx}")
                op.set("name", method)
        
        # Add relationships
        for rel in diagram.relationships:
            assoc = ET.SubElement(model, "packagedElement")
            assoc.set("xmi:type", "uml:Association")
            assoc.set("xmi:id", rel.id)
            
            # Member ends
            end1 = ET.SubElement(assoc, "memberEnd")
            end1.set("xmi:idref", f"{rel.id}_end1")
            
            end2 = ET.SubElement(assoc, "memberEnd")
            end2.set("xmi:idref", f"{rel.id}_end2")
        
        # Convert to string with pretty print
        xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
        return xml_str
    
    @staticmethod
    def generate_custom_xml(diagram: UMLDiagram) -> str:
        """Generate custom XML representation of UML diagram."""
        root = ET.Element("uml_diagram")
        root.set("id", diagram.id)
        root.set("title", diagram.title)
        root.set("type", diagram.diagram_type)
        root.set("confidence", str(diagram.overall_confidence))
        
        # Components section
        components_elem = ET.SubElement(root, "components")
        for component in diagram.components:
            comp_elem = ET.SubElement(components_elem, "component")
            comp_elem.set("id", component.id)
            comp_elem.set("name", component.name)
            comp_elem.set("type", component.type)
            comp_elem.set("confidence", str(component.confidence_score))
            
            ET.SubElement(comp_elem, "description").text = component.description or ""
            
            if component.attributes:
                attrs = ET.SubElement(comp_elem, "attributes")
                for attr in component.attributes:
                    ET.SubElement(attrs, "attribute").text = attr
            
            if component.methods:
                methods = ET.SubElement(comp_elem, "methods")
                for method in component.methods:
                    ET.SubElement(methods, "method").text = method
        
        # Relationships section
        relationships_elem = ET.SubElement(root, "relationships")
        for rel in diagram.relationships:
            rel_elem = ET.SubElement(relationships_elem, "relationship")
            rel_elem.set("id", rel.id)
            rel_elem.set("type", rel.relationship_type)
            rel_elem.set("confidence", str(rel.confidence_score))
            
            ET.SubElement(rel_elem, "from").text = rel.from_component
            ET.SubElement(rel_elem, "to").text = rel.to_component
            
            if rel.multiplicity_from:
                ET.SubElement(rel_elem, "multiplicity_from").text = rel.multiplicity_from
            if rel.multiplicity_to:
                ET.SubElement(rel_elem, "multiplicity_to").text = rel.multiplicity_to
        
        xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
        return xml_str


# Generator factory
class DiagramGeneratorFactory:
    """Factory for creating diagram generators."""
    
    @staticmethod
    def get_plantuml_generator() -> PlantUMLGenerator:
        return PlantUMLGenerator()
    
    @staticmethod
    def get_xml_generator() -> XMLGenerator:
        return XMLGenerator()
