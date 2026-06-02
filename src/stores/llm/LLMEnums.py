from enum import Enum

class LLMEnums(Enum):
    OPENAI="OPENAI"
    COHERE="COHERE"
    
class OpenAIEnums(Enum):
    SYSTEM="system"
    USER="user"
    ASSISTANT="assistant"
    
class CohereEnums(Enum):
    SYSTEM="SYSTEM"
    USER="USER"
    ASSISTANT="CHATBOT"
    DOCUMENT="search-document"
    QUERY="search-query"
    
class DocumentTypeEnum(Enum):
    DOCUMENT = "document"
    QUERY = "query"