from django.contrib import admin

from .models import (
    Course,
    DailyChallenge,
    Domain,
    Lesson,
    Milestone,
    Profile,
    Progress,
    ReviewCard,
    ReviewLog,
    Specialization,
    Subscription,
    Topic,
)

admin.site.register(Domain)
admin.site.register(Specialization)
admin.site.register(Course)
admin.site.register(Milestone)
admin.site.register(Topic)
admin.site.register(Lesson)
admin.site.register(Profile)
admin.site.register(Progress)
admin.site.register(ReviewCard)
admin.site.register(ReviewLog)
admin.site.register(DailyChallenge)
admin.site.register(Subscription)
