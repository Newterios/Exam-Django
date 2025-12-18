from django.contrib import admin
from django.urls import path, include
from Exam import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('signup/', views.signup_view, name='signup'),
    path('', views.note_list, name='home'),
    path('archived/', views.archived_notes, name='archived_notes'),
    path('create/', views.create_note, name='create_note'),
    path('note/<int:pk>/', views.edit_note, name='edit_note'),
    path('note/<int:pk>/archive/', views.archive_note_action, name='archive_note_action'),
    path('note/<int:pk>/unarchive/', views.unarchive_note_action, name='unarchive_note_action'),
    path('note/<int:pk>/delete/', views.delete_note, name='delete_note'),
    path('tag/<str:tag_name>/', views.notes_by_tag, name='notes_by_tag'),
    path('settings/', views.settings_view, name='settings'),
]