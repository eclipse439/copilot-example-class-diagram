from typing import Any


class ResultPair[T: LearningActivity]():
    student_id: str
    expected: T
    actual: T
    feedback_metrics: FeedbackMetrics
    time_spent: float
    matches: bool = False
    
    def to_dict(self) -> dict[str, Any]:
        return {}
