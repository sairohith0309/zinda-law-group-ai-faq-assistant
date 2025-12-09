from django.contrib import admin
from django.urls import path
from qa import views as qa_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # API endpoints
    path('api/faqs/', qa_views.list_faqs, name='list_faqs'),
    path('api/interactions/', qa_views.list_interactions, name='list_interactions'),
    path('api/ask/', qa_views.ask_question, name='ask_question'),
]