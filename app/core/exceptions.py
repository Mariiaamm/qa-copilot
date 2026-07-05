class RequirementError(Exception):
    """Base exception for requirement issues"""

class EmptyRequirementError(RequirementError):
    """Raised when requirement is empty"""

class AIResponseValidationError(Exception):
    """Raised when AI response fails validation"""
    pass

class AppBaseException(Exception):
    pass

class ParsingError(AppBaseException):
    """Raised when AI response cannot be parsed"""
    pass

class ValidationError(AppBaseException):
    """Raised when structured data is invalid"""
    pass

class AIClientError(AppBaseException): 
    """Raised when AI client encounters an error"""
    pass
