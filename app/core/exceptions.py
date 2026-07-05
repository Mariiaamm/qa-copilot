class RequirementError(Exception):
    """Base exception for requirement issues"""

class EmptyRequirementError(RequirementError):
    """Raised when requirement is empty"""

class AIResponseValidationError(Exception):
    pass
