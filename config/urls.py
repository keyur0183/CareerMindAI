from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from career import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.CareerLoginView.as_view(), name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.signout, name='logout'),
    path('careers/', views.explore_careers, name='explore_careers'),
    path('careers/<slug:slug>/', views.career_detail_slug, name='career_detail_slug'),
    path('roadmap/', views.career_roadmap, name='career_roadmap'),
    path('api/skills/', views.skill_autocomplete, name='skill_autocomplete'),
    path('api/chat/', views.chat_api, name='chat_api'),
    path('api/profile/add-skills/', views.add_profile_skills_api, name='add_profile_skills_api'),
    path('api/career-compare/', views.career_compare_api, name='career_compare_api'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('chatbot/clear/', views.clear_chat, name='clear_chat'),
    path('profile/', views.profile, name='profile'),
    path('profile/resume/', views.resume_download, name='resume_download'),
    path('assessment/<int:assessment_id>/', views.assessment_detail_legacy, name='assessment_detail_legacy'),
    path('assessment/<slug:slug>/', views.assessment_detail, name='assessment_detail'),
    path('assessment/<slug:slug>/pdf/', views.assessment_pdf, name='assessment_pdf'),
    path('career-detail/', views.career_detail, name='career_detail'),
    path('password-reset/', auth_views.PasswordResetView.as_view(
        template_name='registration/password_reset_form.html',
    ), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='registration/password_reset_done.html',
    ), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='registration/password_reset_confirm.html',
    ), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(
        template_name='registration/password_reset_complete.html',
    ), name='password_reset_complete'),
]
