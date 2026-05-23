from django.contrib import admin

from signlanguageapp.models import *

# Register your models here.
admin.site.register(LoginTable)
admin.site.register(UserTable)
admin.site.register(ComplaintTable)
admin.site.register(feedbackTable)
admin.site.register(RatingTable)

