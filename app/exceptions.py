class ResearchAssistantException(Exception):
    """Base exception for the research assistant."""
    pass


class LLMException(ResearchAssistantException):
    """Raised when Gemini API operations fail."""
    pass


class SearchException(ResearchAssistantException):
    """Raised when web search operations fail."""
    pass


class AgentException(ResearchAssistantException):
    """Raised when an individual agent fails."""
    pass


class WorkflowException(ResearchAssistantException):
    """Raised when the research workflow fails."""
    pass
