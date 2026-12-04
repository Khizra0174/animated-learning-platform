from rest_framework import serializers

from .models import (
    ChallengeAttempt,
    Course,
    DailyChallenge,
    Domain,
    Lesson,
    Milestone,
    Progress,
    ReviewCard,
    Specialization,
    Topic,
)


def _localized(value, locale):
    """Pick the requested locale from an i18n dict, falling back to English."""
    if not isinstance(value, dict):
        return value
    return value.get(locale) or value.get("en") or next(iter(value.values()), "")


class LessonSummarySerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = ["slug", "title", "order", "estimated_minutes"]

    def get_title(self, obj):
        return _localized(obj.title_i18n, self.context.get("locale", "en"))


class TopicSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    lessons = LessonSummarySerializer(many=True, read_only=True)

    class Meta:
        model = Topic
        fields = ["slug", "title", "order", "lessons"]

    def get_title(self, obj):
        return _localized(obj.title_i18n, self.context.get("locale", "en"))


class MilestoneSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    topics = TopicSerializer(many=True, read_only=True)

    class Meta:
        model = Milestone
        fields = ["slug", "title", "order", "topics"]

    def get_title(self, obj):
        return _localized(obj.title_i18n, self.context.get("locale", "en"))


class CourseSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    milestones = MilestoneSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = ["slug", "title", "order", "milestones"]

    def get_title(self, obj):
        return _localized(obj.title_i18n, self.context.get("locale", "en"))


class SpecializationSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    courses = CourseSerializer(many=True, read_only=True)

    class Meta:
        model = Specialization
        fields = ["slug", "name", "order", "courses"]

    def get_name(self, obj):
        return _localized(obj.name_i18n, self.context.get("locale", "en"))


class DomainSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    specializations = SpecializationSerializer(many=True, read_only=True)

    class Meta:
        model = Domain
        fields = ["slug", "name", "order", "specializations"]

    def get_name(self, obj):
        return _localized(obj.name_i18n, self.context.get("locale", "en"))


class LessonDetailSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = [
            "slug",
            "title",
            "order",
            "estimated_minutes",
            "lesson_json",
            "sources",
            "summary_key_points",
        ]

    def get_title(self, obj):
        return _localized(obj.title_i18n, self.context.get("locale", "en"))


class ProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Progress
        fields = ["lesson", "step", "completed_at"]
        read_only_fields = ["completed_at"]


class ReviewCardSerializer(serializers.ModelSerializer):
    lesson_slug = serializers.SlugRelatedField(
        source="lesson", slug_field="slug", read_only=True
    )

    class Meta:
        model = ReviewCard
        fields = ["id", "lesson_slug", "key_point", "ease_step", "due_at"]


class DailyChallengeSerializer(serializers.ModelSerializer):
    specialization = serializers.SlugRelatedField(slug_field="slug", read_only=True)

    class Meta:
        model = DailyChallenge
        fields = ["id", "specialization", "date", "payload", "points"]


class ChallengeAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChallengeAttempt
        fields = ["challenge", "score"]
