from typing import Optional

class StandardMetrics():
    """
    Class representing standard metrics for various learning activities.
    """
    accuracy_standard: Optional[float] = None
    time_spent_standard: Optional[float] = None
    f1_standard: Optional[float] = None
    attempt_threshold: Optional[int] = None
    completion_percentage_standard: Optional[float] = None
    passing_objectives: dict[str, int] = {}
    quality_score_standard: Optional[float] = None
    interaction_score_standard: Optional[float] = None
    advanced_passing_objectives: dict[str, int] = {}
    
    @classmethod
    def default_quiz_standard_data(cls) -> "StandardMetrics":
        return cls()
    
    @classmethod
    def default_discussion_standard_data(cls) -> 'StandardMetrics':
        return cls()
    
    @classmethod
    def default_assignment_standard_data(cls) -> 'StandardMetrics':
        return cls()
