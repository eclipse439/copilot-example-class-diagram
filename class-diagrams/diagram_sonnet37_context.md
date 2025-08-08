```mermaid
classDiagram
  class PerformanceMetricType {
    passes_standard(standards: Dict[str, float]) bool
  }
  
  class AssignmentPerformanceMetrics {
    average_score : float
    completed_submissions : int
    feedback_response_metrics : Optional[FeedbackResponseMetrics]
    grade_accuracy : float
    rubric_alignment : float | None
    student_attempts : int
    submission_percentage : float
    submission_timing : bool
    passes_standard(standards: Dict[str, float]) bool
  }
  
  class CoursePerformanceMetrics {
    assignment_results : Mapping[int, Sequence[ResultPair[AssignmentSubmission]]]
    discussion_interactions : Optional[Mapping[int, Sequence[ResultPair[DiscussionPost]]]]
    engagement_metrics : Sequence[EngagementMetrics]
    exam_results : Optional[Mapping[int, Sequence[ResultPair[ExamScore]]]]
    mean_attention_duration_percentage : float
    mean_completion_percentage : float
    mean_content_comprehension : float
    mean_course_quiz_score : float
    mean_course_quiz_score_without_skipped : float
    mean_resource_utilization : float
    media_metrics : Sequence[MediaInteractionMetrics]
    num_activities_completed : int
    num_learning_objectives : int
    quiz_results : Mapping[int, Sequence[ResultPair[QuizAnswer]]]
    discussion_metrics_by_topic
    quiz_metrics_by_difficulty
    quiz_metrics_by_module
    quiz_metrics_by_topic
    quiz_metrics_without_skipped_by_module
    final_report() dict[str, str | PerformanceChartConfig]
    final_statistics() dict[str, float]
    quiz_performance_chart(quiz_metrics: Mapping[int, QuizTopicPerformanceMetrics], title: str) PerformanceChartConfig
    to_json() dict[str, Any]
  }
  
  class DiscussionPerformanceMetrics {
    completed_posts : int
    engagement_score : float
    participation_percentage : float
    peer_interaction_score : float
    relevance_score : float
    response_depth : float
    response_quality : float
    response_time : float
    sentiment_score : float
    student_attempts : int
    passes_standard(standards: Dict[str, float]) bool
  }
  
  class LearningAnalytics {
    assignment_standard_data : StandardMetrics
    computer_science : CoursePerformanceMetrics
    business : CoursePerformanceMetrics
    discussion_standard_data : StandardMetrics
    humanities : CoursePerformanceMetrics
    languages : CoursePerformanceMetrics
    mathematics : CoursePerformanceMetrics
    quiz_standard_data : StandardMetrics
    sciences : CoursePerformanceMetrics
    assignment_advanced_standards
    assignment_basic_standards
    discussion_advanced_standards
    discussion_basic_standards
    quiz_advanced_standards
    quiz_basic_standards
    final_report() dict[str, str | PerformanceChartConfig]
    final_statistics() dict[str, float]
    to_json() dict[str, Any]
  }
  
  class ModuleMetrics {
    assignment_results : Mapping[int, ResultPair[AssignmentSubmission]]
    attention_duration : float
    completion_percentage : float
    content_comprehension : float
    discussion_metrics : Sequence[MediaInteractionMetrics]
    engagement_metrics : Sequence[EngagementMetrics]
    exam_results : Mapping[int, ResultPair[ExamScore]]
    num_activities_completed : int
    quiz_results : Mapping[int, ResultPair[QuizAnswer]]
    quiz_score : float
    quiz_score_without_skipped : float
    time_spent_percentage : float
    aggregate(metrics: Sequence[Self]) LearningAnalytics
    to_json() Dict[str, Any]
  }
  
  class QuizPerformanceMetrics {
    accuracy : float
    completed_attempts : int
    completion_percentage : float
    difficulty_index : float
    f1 : float
    precision : float
    recall : float
    student_attempts : int
    time_on_question : float | None
    passes_standard(standards: Dict[str, float]) bool
  }
  
  class ResultPair {
    T : LearningActivity
    actual : T
    expected : T
    feedback_metrics : FeedbackMetrics
    matches : bool
    student_id : str
    time_spent : float
    to_dict() dict[str, Any]
  }
  
  class StandardMetrics {
    accuracy_standard : Optional[float]
    advanced_passing_objectives : dict[str, int]
    attempt_threshold : Optional[int]
    completion_percentage_standard : Optional[float]
    f1_standard : Optional[float]
    interaction_score_standard : Optional[float]
    passing_objectives : dict[str, int]
    quality_score_standard : Optional[float]
    time_spent_standard : Optional[float]
    default_assignment_standard_data() StandardMetrics
    default_discussion_standard_data() StandardMetrics
    default_quiz_standard_data() StandardMetrics
  }
  
  %% Inheritance relationships
  AssignmentPerformanceMetrics --|> PerformanceMetricType
  DiscussionPerformanceMetrics --|> PerformanceMetricType
  QuizPerformanceMetrics --|> PerformanceMetricType
  
  %% Composition relationships
  LearningAnalytics o-- CoursePerformanceMetrics : computer_science
  LearningAnalytics o-- CoursePerformanceMetrics : business
  LearningAnalytics o-- CoursePerformanceMetrics : mathematics
  LearningAnalytics o-- CoursePerformanceMetrics : humanities
  LearningAnalytics o-- CoursePerformanceMetrics : sciences
  LearningAnalytics o-- CoursePerformanceMetrics : languages
  LearningAnalytics o-- StandardMetrics : quiz_standard_data
  LearningAnalytics o-- StandardMetrics : discussion_standard_data
  LearningAnalytics o-- StandardMetrics : assignment_standard_data
  
  %% Association relationships
  ModuleMetrics ..> LearningAnalytics : creates via aggregate()
```
