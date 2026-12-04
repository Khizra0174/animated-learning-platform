from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from .models import Course, Domain, Lesson, Milestone, ReviewCard, Specialization, Topic
from .reviews import REVIEW_INTERVALS_DAYS, next_ease_step


class ReviewSchedulerTests(TestCase):
    def test_intervals_are_1_3_7_14_30(self):
        self.assertEqual(REVIEW_INTERVALS_DAYS, [1, 3, 7, 14, 30])

    def test_again_resets_to_first_interval(self):
        self.assertEqual(next_ease_step(3, "again"), 0)

    def test_hard_repeats_same_interval(self):
        self.assertEqual(next_ease_step(2, "hard"), 2)

    def test_good_advances_one_step(self):
        self.assertEqual(next_ease_step(1, "good"), 2)

    def test_easy_skips_one_step(self):
        self.assertEqual(next_ease_step(1, "easy"), 3)

    def test_steps_clamp_at_last_interval(self):
        self.assertEqual(next_ease_step(4, "good"), 4)
        self.assertEqual(next_ease_step(4, "easy"), 4)

    def test_unknown_grade_raises(self):
        with self.assertRaises(ValueError):
            next_ease_step(0, "perfect")


class CatalogueEndpointTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        domain = Domain.objects.create(slug="technology", name_i18n={"en": "Technology"})
        spec = Specialization.objects.create(
            domain=domain, slug="software-engineering",
            name_i18n={"en": "Software Engineering"},
        )
        course = Course.objects.create(
            specialization=spec, slug="system-design",
            title_i18n={"en": "System Design"},
        )
        milestone = Milestone.objects.create(
            course=course, slug="m1-foundations",
            title_i18n={"en": "Foundations"},
        )
        topic = Topic.objects.create(
            milestone=milestone, slug="t1-requests",
            title_i18n={"en": "How a Request Travels"},
        )
        self.lesson = Lesson.objects.create(
            topic=topic,
            slug="how-a-request-travels",
            title_i18n={"en": "How a Request Travels"},
            lesson_json={"steps": []},
            sources=[{"title": "Example source", "url": "https://example.com"}],
            summary_key_points=["A cache hit avoids a database read."],
        )

    def test_catalogue_returns_full_hierarchy(self):
        resp = self.client.get(reverse("catalogue"))
        self.assertEqual(resp.status_code, 200)
        domain = resp.json()["results"][0]
        self.assertEqual(domain["slug"], "technology")
        lesson = domain["specializations"][0]["courses"][0]["milestones"][0]["topics"][0]["lessons"][0]
        self.assertEqual(lesson["slug"], "how-a-request-travels")

    def test_lesson_detail_returns_json_and_summary(self):
        resp = self.client.get(reverse("lesson-detail", args=["how-a-request-travels"]))
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["summary_key_points"],
                         ["A cache hit avoids a database read."])

    def test_completing_lesson_seeds_review_card(self):
        user = get_user_model().objects.create_user(username="learner", password="pw123456")
        self.client.force_authenticate(user=user)
        resp = self.client.post(reverse("progress"), {
            "lesson": self.lesson.pk, "step": 11, "completed": True,
        }, format="json")
        self.assertEqual(resp.status_code, 200)
        card = ReviewCard.objects.get(user=user)
        self.assertEqual(card.key_point, "A cache hit avoids a database read.")
        self.assertLessEqual(
            card.due_at, timezone.now() + timedelta(days=1, minutes=1)
        )
