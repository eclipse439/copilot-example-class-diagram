from typing import Dict
from .performance_metric_type import PerformanceMetricType


class QuizPerformanceMetrics(PerformanceMetricType):
    accuracy: float
    time_on_question: float | None
    f1: float
    student_attempts: int
    completed_attempts: int
    completion_percentage: float
    precision: float
    recall: float
    difficulty_index: float
    
    def passes_standard(self, standards: Dict[str, float]) -> bool:
        if standards:
            return True
        return False
