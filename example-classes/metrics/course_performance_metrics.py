from typing import Mapping, Sequence, Any, Optional
from functools import cached_property
from .result_pair import ResultPair
from .quiz_performance_metrics import QuizPerformanceMetrics
from .discussion_performance_metrics import DiscussionPerformanceMetrics


class CoursePerformanceMetrics():
    """
    Class representing performance metrics for a course.
    """
    # Fields with types in the diagram
    quiz_results: Mapping[int, Sequence[ResultPair[QuizAnswer]]] = Field(default_factory=dict)
    engagement_metrics: Sequence[EngagementMetrics] = Field(default_factory=list)
    assignment_results: Mapping[int, Sequence[ResultPair[AssignmentSubmission]]] = Field(default_factory=dict)
    media_metrics: Sequence[MediaInteractionMetrics] = Field(default_factory=list)
    discussion_interactions: Optional[Mapping[int, Sequence[ResultPair[DiscussionPost]]]] = Field(default_factory=dict)
    mean_content_comprehension: float = 0.0
    mean_course_quiz_score: float = 0.0
    mean_course_quiz_score_without_skipped: float = 0.0
    mean_completion_percentage: float = 0.0
    mean_attention_duration_percentage: float = 0.0
    mean_resource_utilization: float = 0.0
    num_activities_completed: int = 0
    num_learning_objectives: int = 0
    exam_results: Optional[Mapping[int, Sequence[ResultPair[ExamScore]]]] = Field(default_factory=dict)
    
    @computed_field
    @cached_property
    def quiz_metrics_by_difficulty(self) -> Mapping[int, QuizPerformanceMetrics]:
        return {}
    
    @computed_field
    @cached_property
    def quiz_metrics_by_topic(self) -> Mapping[int, QuizPerformanceMetrics]:
        return {}
    
    @computed_field
    @cached_property
    def discussion_metrics_by_topic(self) -> Mapping[int, DiscussionPerformanceMetrics]:
        return {}
    
    @computed_field
    @cached_property
    def quiz_metrics_by_module(self) -> Mapping[int, QuizPerformanceMetrics]:
        return {}
    
    @computed_field
    @cached_property
    def quiz_metrics_without_skipped_by_module(self) -> Mapping[int, QuizPerformanceMetrics]:
        return {}

    
    def final_report(self) -> dict[str, str | PerformanceChartConfig]:
        return {
            "summary": "Course Performance Summary",
            "charts": PerformanceChartConfig()
        }
    
    def final_statistics(self) -> dict[str, float]:
        return {"statistic": 0.0}
    
    def quiz_performance_chart(self, quiz_metrics: Mapping[int, QuizTopicPerformanceMetrics], title: str) -> PerformanceChartConfig:
        return PerformanceChartConfig(quiz_metrics, title)
    
    def to_json(self) -> dict[str, Any]:
        return {}
