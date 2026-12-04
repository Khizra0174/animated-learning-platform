from django.utils import timezone
from rest_framework import generics, permissions, status, views
from rest_framework.response import Response

from .models import (
    ChallengeAttempt,
    DailyChallenge,
    Domain,
    Lesson,
    Progress,
    ReviewCard,
    ReviewLog,
)
from .reviews import REVIEW_INTERVALS_DAYS, next_due_at
from .serializers import (
    ChallengeAttemptSerializer,
    DailyChallengeSerializer,
    DomainSerializer,
    LessonDetailSerializer,
    ProgressSerializer,
    ReviewCardSerializer,
)


class CatalogueView(generics.ListAPIView):
    """GET /api/v1/catalogue/ — full hierarchy in the requested locale."""

    permission_classes = [permissions.AllowAny]
    serializer_class = DomainSerializer
    queryset = Domain.objects.prefetch_related(
        "specializations__courses__milestones__topics__lessons"
    ).all()

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["locale"] = self.request.query_params.get("locale", "en")
        return ctx


class LessonDetailView(generics.RetrieveAPIView):
    """GET /api/v1/lessons/<slug>/ — full lesson JSON for the player."""

    permission_classes = [permissions.AllowAny]
    serializer_class = LessonDetailSerializer
    queryset = Lesson.objects.all()
    lookup_field = "slug"

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["locale"] = self.request.query_params.get("locale", "en")
        return ctx


class ProgressView(views.APIView):
    """POST /api/v1/progress/ — save step/completion.

    Completing a lesson (``completed: true``) creates one ReviewCard per
    summary key point, due in 1 day — the spaced-review queue is born here.
    """

    def post(self, request):
        serializer = ProgressSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        lesson = serializer.validated_data["lesson"]
        completed = bool(request.data.get("completed"))
        progress, _ = Progress.objects.update_or_create(
            user=request.user,
            lesson=lesson,
            defaults={
                "step": serializer.validated_data["step"],
                "completed_at": timezone.now() if completed else None,
            },
        )
        if completed:
            self._seed_review_cards(request.user, lesson)
        return Response(ProgressSerializer(progress).data, status=status.HTTP_200_OK)

    @staticmethod
    def _seed_review_cards(user, lesson):
        for point in lesson.summary_key_points or []:
            ReviewCard.objects.get_or_create(
                user=user,
                lesson=lesson,
                key_point=point,
                defaults={
                    "due_at": timezone.now()
                    + timezone.timedelta(days=REVIEW_INTERVALS_DAYS[0])
                },
            )


class ReviewsDueView(generics.ListAPIView):
    """GET /api/v1/reviews/due/ — today's spaced-review queue."""

    serializer_class = ReviewCardSerializer

    def get_queryset(self):
        return ReviewCard.objects.filter(
            user=self.request.user, due_at__lte=timezone.now()
        ).order_by("due_at")


class ReviewGradeView(views.APIView):
    """POST /api/v1/reviews/<id>/grade/ — grade Again/Hard/Good/Easy."""

    def post(self, request, pk):
        card = generics.get_object_or_404(ReviewCard, pk=pk, user=request.user)
        grade = request.data.get("grade")
        if grade not in dict(ReviewLog.GRADE_CHOICES):
            return Response(
                {"detail": "grade must be one of again, hard, good, easy"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        due_at, step = next_due_at(timezone.now(), card.ease_step, grade)
        card.ease_step = step
        card.due_at = due_at
        card.save(update_fields=["ease_step", "due_at"])
        ReviewLog.objects.create(card=card, grade=grade)
        return Response(ReviewCardSerializer(card).data)


class ChallengesTodayView(generics.ListAPIView):
    """GET /api/v1/challenges/today/ — today's challenge per specialization."""

    permission_classes = [permissions.AllowAny]
    serializer_class = DailyChallengeSerializer

    def get_queryset(self):
        return DailyChallenge.objects.filter(date=timezone.localdate())


class ChallengeAttemptView(views.APIView):
    """POST /api/v1/challenges/attempt/ — submit a challenge attempt."""

    def post(self, request):
        serializer = ChallengeAttemptSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        attempt, _ = ChallengeAttempt.objects.update_or_create(
            challenge=serializer.validated_data["challenge"],
            user=request.user,
            defaults={"score": serializer.validated_data["score"]},
        )
        return Response(ChallengeAttemptSerializer(attempt).data)


class StripeWebhookView(views.APIView):
    """POST /api/v1/webhooks/stripe/ — STUB.

    Fill in with Stripe signature verification (STRIPE_WEBHOOK_SECRET) and
    Subscription upserts. Deliberately not wired to Stripe until keys exist.
    """

    permission_classes = [permissions.AllowAny]

    def post(self, request):
        return Response(
            {"detail": "Stripe webhook not configured yet"},
            status=status.HTTP_501_NOT_IMPLEMENTED,
        )
