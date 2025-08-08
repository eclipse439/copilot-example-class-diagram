from typing import Dict
from .performance_metric_type import PerformanceMetricType
class DiscussionPerformanceMetrics(PerformanceMetricType):
    engagement_score: float
    sentiment_score: float
    student_attempts: int
    completed_posts: int
    participation_percentage: float
    response_quality : float
    response_depth : float
    response_time : float
    relevance_score : float
    peer_interaction_score : float

    def passes_standard(self, standards: Dict[str, float]) -> bool:
        if standards:
            return True
        return False
