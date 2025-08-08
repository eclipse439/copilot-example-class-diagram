# Metrics Package Class Diagram

This document contains a class diagram for the metrics package, which is used for tracking various learning performance metrics.

## Class Diagram (Mermaid Syntax)

```mermaid
classDiagram
    class BaseModel {
        <<Pydantic>>
    }

    class PerformanceMetricType {
        +passes_standard(standards: Dict[str, float]) bool
    }

    class StandardMetrics {
        +accuracy_standard: Optional[float]
        +time_spent_standard: Optional[float]
        +f1_standard: Optional[float]
        +attempt_threshold: Optional[int]
        +completion_percentage_standard: Optional[float]
        +passing_objectives: dict[str, int]
        +quality_score_standard: Optional[float]
        +interaction_score_standard: Optional[float]
        +advanced_passing_objectives: dict[str, int]
        +default_quiz_standard_data() StandardMetrics
        +default_discussion_standard_data() StandardMetrics
        +default_assignment_standard_data() StandardMetrics
    }

    class QuizPerformanceMetrics {
        +accuracy: float
        +time_on_question: float | None
        +f1: float
        +student_attempts: int
        +completed_attempts: int
        +completion_percentage: float
        +precision: float
        +recall: float
        +difficulty_index: float
        +passes_standard(standards: Dict[str, float]) bool
    }

    class DiscussionPerformanceMetrics {
        +engagement_score: float
        +sentiment_score: float
        +student_attempts: int
        +completed_posts: int
        +participation_percentage: float
        +response_quality: float
        +response_depth: float
        +response_time: float
        +relevance_score: float
        +peer_interaction_score: float
        +passes_standard(standards: Dict[str, float]) bool
    }

    class AssignmentPerformanceMetrics {
        +grade_accuracy: float
        +submission_timing: bool
        +average_score: float
        +rubric_alignment: float | None
        +feedback_response_metrics: Optional[FeedbackResponseMetrics]
        +student_attempts: int
        +completed_submissions: int
        +submission_percentage: float
        +passes_standard(standards: Dict[str, float]) bool
    }

    class ResultPair~T~ {
        +student_id: str
        +expected: T
        +actual: T
        +feedback_metrics: FeedbackMetrics
        +time_spent: float
        +matches: bool
        +to_dict() dict[str, Any]
    }

    class FeedbackMetrics {
        <<referenced>>
    }

    class ModuleMetrics {
        +content_comprehension: float
        +quiz_results: Mapping[int, ResultPair[QuizAnswer]]
        +engagement_metrics: Sequence[EngagementMetrics]
        +assignment_results: Mapping[int, ResultPair[AssignmentSubmission]]
        +discussion_metrics: Sequence[MediaInteractionMetrics]
        +completion_percentage: float
        +num_activities_completed: int
        +attention_duration: float
        +time_spent_percentage: float
        +quiz_score: float
        +quiz_score_without_skipped: float
        +exam_results: Mapping[int, ResultPair[ExamScore]]
        +aggregate(metrics: Sequence[Self]) LearningAnalytics
        +to_json() Dict[str, Any]
    }

    class EngagementMetrics {
        <<referenced>>
    }

    class MediaInteractionMetrics {
        <<referenced>>
    }

    class CoursePerformanceMetrics {
        +quiz_results: Mapping[int, Sequence[ResultPair[QuizAnswer]]]
        +engagement_metrics: Sequence[EngagementMetrics]
        +assignment_results: Mapping[int, Sequence[ResultPair[AssignmentSubmission]]]
        +media_metrics: Sequence[MediaInteractionMetrics]
        +discussion_interactions: Optional[Mapping[int, Sequence[ResultPair[DiscussionPost]]]]
        +mean_content_comprehension: float
        +mean_course_quiz_score: float
        +mean_course_quiz_score_without_skipped: float
        +mean_completion_percentage: float
        +mean_attention_duration_percentage: float
        +mean_resource_utilization: float
        +num_activities_completed: int
        +num_learning_objectives: int
        +exam_results: Optional[Mapping[int, Sequence[ResultPair[ExamScore]]]]
        +quiz_metrics_by_difficulty: Mapping[int, QuizPerformanceMetrics]
        +quiz_metrics_by_topic: Mapping[int, QuizPerformanceMetrics]
        +discussion_metrics_by_topic: Mapping[int, DiscussionPerformanceMetrics]
        +quiz_metrics_by_module: Mapping[int, QuizPerformanceMetrics]
        +quiz_metrics_without_skipped_by_module: Mapping[int, QuizPerformanceMetrics]
        +final_report() dict[str, str | PerformanceChartConfig]
        +final_statistics() dict[str, float]
        +quiz_performance_chart(quiz_metrics: Mapping[int, QuizTopicPerformanceMetrics], title: str) PerformanceChartConfig
        +to_json() dict[str, Any]
    }

    class QuizTopicPerformanceMetrics {
        <<referenced>>
    }

    class PerformanceChartConfig {
        <<referenced>>
    }

    class LearningAnalytics {
        +quiz_standard_data: StandardMetrics
        +discussion_standard_data: StandardMetrics
        +computer_science: CoursePerformanceMetrics
        +business: CoursePerformanceMetrics
        +mathematics: CoursePerformanceMetrics
        +humanities: CoursePerformanceMetrics
        +sciences: CoursePerformanceMetrics
        +assignment_standard_data: StandardMetrics
        +languages: CoursePerformanceMetrics
        +quiz_advanced_standards: dict[str, float]
        +quiz_basic_standards: dict[str, float]
        +discussion_advanced_standards: dict[str, float]
        +discussion_basic_standards: dict[str, float]
        +assignment_advanced_standards: dict[str, float]
        +assignment_basic_standards: dict[str, float]
        +final_report() dict[str, str | PerformanceChartConfig]
        +final_statistics() dict[str, float]
        +to_json() dict[str, Any]
    }

    
    BaseModel <|-- PerformanceMetricType
    BaseModel <|-- StandardMetrics
    BaseModel <|-- ResultPair
    BaseModel <|-- CoursePerformanceMetrics
    BaseModel <|-- LearningAnalytics
    
    PerformanceMetricType <|-- QuizPerformanceMetrics
    PerformanceMetricType <|-- DiscussionPerformanceMetrics
    PerformanceMetricType <|-- AssignmentPerformanceMetrics
    
    ResultPair --> FeedbackMetrics
    
    ModuleMetrics --> ResultPair
    ModuleMetrics --> EngagementMetrics
    ModuleMetrics --> MediaInteractionMetrics
    ModuleMetrics --> LearningAnalytics
    
    CoursePerformanceMetrics --> ResultPair
    CoursePerformanceMetrics --> EngagementMetrics
    CoursePerformanceMetrics --> MediaInteractionMetrics
    CoursePerformanceMetrics --> QuizPerformanceMetrics
    CoursePerformanceMetrics --> DiscussionPerformanceMetrics
    CoursePerformanceMetrics --> QuizTopicPerformanceMetrics
    CoursePerformanceMetrics --> PerformanceChartConfig
    
    LearningAnalytics --> StandardMetrics
    LearningAnalytics --> CoursePerformanceMetrics
    LearningAnalytics --> PerformanceChartConfig
```

## Class Descriptions

### Core Classes

- **PerformanceMetricType**: Base class for different performance metric types. Inherits from Pydantic's BaseModel.
  
- **StandardMetrics**: Defines standard thresholds for various metrics.

- **ResultPair**: Generic class representing a pair of expected and actual learning activity results.

### Performance Metric Classes

- **QuizPerformanceMetrics**: Metrics specific to quiz performance.
  
- **DiscussionPerformanceMetrics**: Metrics for evaluating discussion participation.
  
- **AssignmentPerformanceMetrics**: Metrics for assignment submissions and grades.

### Aggregation Classes

- **ModuleMetrics**: Aggregates metrics at the module level.
  
- **CoursePerformanceMetrics**: Aggregates metrics at the course level.
  
- **LearningAnalytics**: Top-level class for analytics across different course subjects.

### Referenced Classes

These classes are referenced but not fully defined in the code samples:

- FeedbackMetrics
- EngagementMetrics
- MediaInteractionMetrics
- QuizTopicPerformanceMetrics
- PerformanceChartConfig
