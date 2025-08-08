from typing import Dict, Optional
from .performance_metric_type import PerformanceMetricType


class AssignmentPerformanceMetrics(PerformanceMetricType):
    """
    Class representing performance metrics for assignments.
    """

    grade_accuracy: float
    submission_timing: bool
    average_score: float
    rubric_alignment: float | None
    feedback_response_metrics: Optional[FeedbackResponseMetrics]
    student_attempts: int
    completed_submissions: int
    submission_percentage: float
    
    def passes_standard(self, standards: Dict[str, float]) -> bool:
        return True
