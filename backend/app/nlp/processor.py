"""NLP Processing module for SRS document analysis."""

import re
import logging

import spacy
import spacy.cli
from typing import List, Dict, Tuple, Set
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.tag import pos_tag
from nltk.chunk import ne_chunk
from nltk.corpus import wordnet
import nltk

# configure logger for module
logger = logging.getLogger(__name__)

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    try:
        nltk.download('punkt_tab')
    except:
        nltk.download('punkt')

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')


class NLPProcessor:
    """Handles NLP processing of SRS documents."""
    
    def __init__(self, spacy_model: str = "en_core_web_sm"):
        """Initialize NLP processor with spaCy model."""
        try:
            self.nlp = spacy.load(spacy_model)
        except OSError as e:
            # spaCy model not available; attempt to download and reload
            logger.warning("spaCy model '%s' not found, trying to download it...", spacy_model)
            try:
                spacy.cli.download(spacy_model)
                self.nlp = spacy.load(spacy_model)
            except Exception as inner_e:
                logger.error(
                    "failed to download or load spaCy model '%s': %s",
                    spacy_model,
                    inner_e,
                )
                self.nlp = None
    
    def preprocess_document(self, text: str) -> str:
        """Preprocess raw SRS document text."""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep structural elements
        text = re.sub(r'[^\w\s\.\,\-\:\;]', '', text)
        return text.strip()
    
    def extract_sentences(self, text: str) -> List[str]:
        """Extract sentences from text."""
        return sent_tokenize(text)
    
    def extract_entities(self, text: str) -> List[Tuple[str, str]]:
        """Extract named entities from text using spaCy."""
        if not self.nlp:
            return []
        
        doc = self.nlp(text)
        entities = []
        
        for ent in doc.ents:
            # Filter for relevant entity types
            if ent.label_ in ['PERSON', 'ORG', 'PRODUCT', 'GPE']:
                entities.append((ent.text, ent.label_))
        
        return entities
    
    def extract_noun_phrases(self, text: str) -> List[str]:
        """Extract noun phrases that could be UML classes."""
        if not self.nlp:
            return []
        
        doc = self.nlp(text)
        noun_phrases = []
        
        for chunk in doc.noun_chunks:
            # Filter for multi-word or capitalized noun phrases
            if len(chunk.text.split()) > 1 or chunk.text[0].isupper():
                noun_phrases.append(chunk.text)
        
        return noun_phrases
    
    def identify_verbs(self, text: str) -> List[str]:
        """Identify action verbs that could represent methods."""
        if not self.nlp:
            return []
        
        doc = self.nlp(text)
        verbs = []
        
        for token in doc:
            if token.pos_ == 'VERB':
                verbs.append(token.lemma_)
        
        return verbs
    
    def extract_relationships_patterns(self, text: str) -> List[Dict]:
        """Extract relationship patterns from text."""
        relationships = []
        
        # Pattern definitions for different relationship types
        patterns = {
            'inheritance': [
                r'(\w+)\s+(?:is\s+a|inherits\s+from|extends|implements)\s+(\w+)',
                r'(\w+)\s+parent\s+(?:class|type):\s+(\w+)',
            ],
            'association': [
                r'(\w+)\s+(?:has|contains|owns)\s+(?:a|an)\s+(\w+)',
                r'(\w+)\s+associated\s+with\s+(\w+)',
            ],
            'aggregation': [
                r'(\w+)\s+(?:composed\s+of|contains|aggregates)\s+(?:multiple\s+)?(\w+)',
                r'(\w+)\s+aggregate\s+(\w+)',
            ],
            'dependency': [
                r'(\w+)\s+(?:depends\s+on|requires|uses)\s+(\w+)',
                r'(\w+)\s+utilizes\s+(\w+)',
            ],
        }
        
        for rel_type, pattern_list in patterns.items():
            for pattern in pattern_list:
                matches = re.finditer(pattern, text, re.IGNORECASE)
                for match in matches:
                    relationships.append({
                        'type': rel_type,
                        'from': match.group(1),
                        'to': match.group(2),
                        'context': match.group(0)
                    })
        
        return relationships
    
    def calculate_confidence_score(self, 
                                  entity: str, 
                                  context: str, 
                                  frequency: int = 1,
                                  is_capitalized: bool = True) -> float:
        """Calculate confidence score for identified component."""
        score = 0.0
        
        # Capitalization check (UML classes typically capitalized)
        if is_capitalized:
            score += 0.3
        
        # Frequency check (appears multiple times)
        score += min(0.3, frequency * 0.1)
        
        # Context check (appears in requirement context)
        if any(keyword in context.lower() for keyword in ['component', 'module', 'system', 'entity', 'object', 'class']):
            score += 0.2
        
        # Length check (meaningful length)
        if 3 <= len(entity) <= 50:
            score += 0.2
        
        return min(1.0, score)
    
    def identify_uml_components(self, text: str) -> List[Dict]:
        """Identify UML-relevant components from text."""
        components = []
        
        sentences = self.extract_sentences(text)
        noun_phrases = self.extract_noun_phrases(text)
        verbs = self.identify_verbs(text)
        
        # Count component occurrences
        component_freq = {}
        for phrase in noun_phrases:
            component_freq[phrase] = component_freq.get(phrase, 0) + 1
        
        # Create components with confidence scores
        seen = set()
        for component, freq in component_freq.items():
            if component not in seen and len(component) > 2:
                is_capitalized = component[0].isupper()
                confidence = self.calculate_confidence_score(
                    component, text, freq, is_capitalized
                )
                
                if confidence > 0.3:  # Minimum threshold
                    components.append({
                        'name': component,
                        'type': 'Class',
                        'frequency': freq,
                        'confidence': confidence,
                        'attributes': [],
                        'methods': verbs[:3] if verbs else []
                    })
                    seen.add(component)
        
        # Sort by confidence
        components.sort(key=lambda x: x['confidence'], reverse=True)
        
        return components[:20]  # Return top 20 components


# Singleton instance
_nlp_processor = None


def get_nlp_processor(spacy_model: str = "en_core_web_sm") -> NLPProcessor:
    """Get or create NLP processor instance."""
    global _nlp_processor
    if _nlp_processor is None:
        _nlp_processor = NLPProcessor(spacy_model)
    return _nlp_processor
