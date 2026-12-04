"""
Data model for the Animated Learning Platform, per the v2 blueprint
(2026-11-27).

Hierarchy is real foreign keys, not a naming convention:
    Domain -> Specialization -> Course -> Milestone -> Topic -> Lesson

Per-locale text lives in JSON fields (``name_i18n`` / ``title_i18n`` /
``lesson_json``), so a new language never touches player code. Lesson
bodies stay as validated JSON; ``sources`` keeps the research trail and
``summary_key_points`` seeds the spaced-review cards.
"""
from django.conf import settings
from django.db import models


class Domain(models.Model):
    slug = models.SlugField(unique=True)
    name_i18n = models.JSONField(default=dict, help_text="{locale: name}")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "slug"]

    def __str__(self):
        return self.name_i18n.get("en", self.slug)


class Specialization(models.Model):
    domain = models.ForeignKey(
        Domain, on_delete=models.CASCADE, related_name="specializations"
    )
    slug = models.SlugField(unique=True)
    name_i18n = models.JSONField(default=dict, help_text="{locale: name}")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "slug"]

    def __str__(self):
        return self.name_i18n.get("en", self.slug)


class Course(models.Model):
    specialization = models.ForeignKey(
        Specialization, on_delete=models.CASCADE, related_name="courses"
    )
    slug = models.SlugField(unique=True)
    title_i18n = models.JSONField(default=dict, help_text="{locale: title}")
    description_i18n = models.JSONField(default=dict, help_text="{locale: text}")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "slug"]

    def __str__(self):
        return self.title_i18n.get("en", self.slug)


class Milestone(models.Model):
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="milestones"
    )
    slug = models.SlugField(unique=True)
    title_i18n = models.JSONField(default=dict, help_text="{locale: title}")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "slug"]

    def __str__(self):
        return self.title_i18n.get("en", self.slug)


class Topic(models.Model):
    milestone = models.ForeignKey(
        Milestone, on_delete=models.CASCADE, related_name="topics"
    )
    slug = models.SlugField(unique=True)
    title_i18n = models.JSONField(default=dict, help_text="{locale: title}")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "slug"]

    def __str__(self):
        return self.title_i18n.get("en", self.slug)


class Lesson(models.Model):
    topic = models.ForeignKey(
        Topic, on_delete=models.CASCADE, related_name="lessons"
    )
    slug = models.SlugField(unique=True)
    title_i18n = models.JSONField(default=dict, help_text="{locale: title}")
    # Full lesson body: steps, scenes, narration scripts per locale, quiz.
    lesson_json = models.JSONField(default=dict)
    # Research trail: [{title, url}] — the research-first pipeline's sources.
    sources = models.JSONField(default=list)
    # Closing summary; each key point becomes one spaced-review card.
    summary_key_points = models.JSONField(default=list)
    order = models.PositiveIntegerField(default=0)
    estimated_minutes = models.PositiveIntegerField(default=10)

    class Meta:
        ordering = ["order", "slug"]

    def __str__(self):
        return self.title_i18n.get("en", self.slug)


class Profile(models.Model):
    """Per-user fields that live on Django auth, not Supabase Auth."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    PLAN_CHOICES = [("free", "Free"), ("pro", "Pro")]
    plan = models.CharField(max_length=10, choices=PLAN_CHOICES, default="free")
    locale = models.CharField(max_length=10, default="en")
    stripe_customer_id = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.user} ({self.plan})"


class Progress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="progress"
    )
    lesson = models.ForeignKey(
        Lesson, on_delete=models.CASCADE, related_name="progress"
    )
    step = models.PositiveIntegerField(default=0)
    completed_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = [("user", "lesson")]
        verbose_name_plural = "progress"

    def __str__(self):
        return f"{self.user} — {self.lesson} (step {self.step})"


class ReviewCard(models.Model):
    """One card per lesson summary key point, born when a lesson completes."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="review_cards"
    )
    lesson = models.ForeignKey(
        Lesson, on_delete=models.CASCADE, related_name="review_cards"
    )
    key_point = models.TextField()
    ease_step = models.PositiveIntegerField(default=0, help_text="Index into REVIEW_INTERVALS_DAYS")
    due_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["due_at"]

    def __str__(self):
        return f"{self.user} — {self.key_point[:60]}"


class ReviewLog(models.Model):
    GRADE_CHOICES = [
        ("again", "Again"),
        ("hard", "Hard"),
        ("good", "Good"),
        ("easy", "Easy"),
    ]
    card = models.ForeignKey(
        ReviewCard, on_delete=models.CASCADE, related_name="logs"
    )
    grade = models.CharField(max_length=10, choices=GRADE_CHOICES)
    reviewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.card} — {self.grade}"


class DailyChallenge(models.Model):
    specialization = models.ForeignKey(
        Specialization, on_delete=models.CASCADE, related_name="challenges"
    )
    date = models.DateField()
    payload = models.JSONField(default=dict, help_text="Challenge content + answer")
    points = models.PositiveIntegerField(default=50)

    class Meta:
        unique_together = [("specialization", "date")]
        ordering = ["-date"]

    def __str__(self):
        return f"{self.specialization} — {self.date}"


class ChallengeAttempt(models.Model):
    challenge = models.ForeignKey(
        DailyChallenge, on_delete=models.CASCADE, related_name="attempts"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="challenge_attempts"
    )
    score = models.PositiveIntegerField(default=0)
    attempted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [("challenge", "user")]

    def __str__(self):
        return f"{self.user} — {self.challenge} ({self.score})"


class Subscription(models.Model):
    """Written by Stripe webhooks in Django; gates Pro features."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="subscription"
    )
    STATUS_CHOICES = [
        ("active", "Active"),
        ("trialing", "Trialing"),
        ("past_due", "Past due"),
        ("canceled", "Canceled"),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="trialing")
    stripe_subscription_id = models.CharField(max_length=255, blank=True)
    current_period_end = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user} — {self.status}"
