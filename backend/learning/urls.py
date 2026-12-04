from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    CatalogueView,
    ChallengeAttemptView,
    ChallengesTodayView,
    LessonDetailView,
    ProgressView,
    ReviewGradeView,
    ReviewsDueView,
    StripeWebhookView,
)

urlpatterns = [
    path("catalogue/", CatalogueView.as_view(), name="catalogue"),
    path("lessons/<slug:slug>/", LessonDetailView.as_view(), name="lesson-detail"),
    path("progress/", ProgressView.as_view(), name="progress"),
    path("reviews/due/", ReviewsDueView.as_view(), name="reviews-due"),
    path("reviews/<int:pk>/grade/", ReviewGradeView.as_view(), name="review-grade"),
    path("challenges/today/", ChallengesTodayView.as_view(), name="challenges-today"),
    path("challenges/attempt/", ChallengeAttemptView.as_view(), name="challenge-attempt"),
    path("auth/token/", TokenObtainPairView.as_view(), name="token-obtain"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("webhooks/stripe/", StripeWebhookView.as_view(), name="stripe-webhook"),
]
