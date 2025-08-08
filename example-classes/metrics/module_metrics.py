from typing import Mapping, Sequence, Dict, Any, Self
from .result_pair import ResultPair
from .learning_analytics import LearningAnalytics

class ModuleMetrics:
    content_comprehension: float
    quiz_results: Mapping[int, ResultPair[QuizAnswer]]
    engagement_metrics: Sequence[EngagementMetrics]
    assignment_results: Mapping[int, ResultPair[AssignmentSubmission]]
    discussion_metrics: Sequence[MediaInteractionMetrics]
    completion_percentage: float
    num_activities_completed: int
    attention_duration: float
    time_spent_percentage: float
    quiz_score: float
    quiz_score_without_skipped: float
    exam_results: Mapping[int, ResultPair[ExamScore]]

    @classmethod
    def aggregate(cls, metrics: Sequence[Self]) -> "LearningAnalytics":
        return LearningAnalytics()
    
    def to_json(self) -> Dict[str, Any]:
        return {}
