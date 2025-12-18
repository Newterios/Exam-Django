from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .models import Note, Tag
from .forms import NoteForm


def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


@login_required
def note_list(request):
    notes = Note.objects.filter(user=request.user, is_archived=False).order_by('-last_updated')
    all_tags = Tag.objects.filter(note__user=request.user).distinct()
    return render(request, 'note_list.html', {'notes': notes, 'tags': all_tags, 'page_title': 'All Notes'})


@login_required
def archived_notes(request):
    notes = Note.objects.filter(user=request.user, is_archived=True).order_by('-last_updated')
    all_tags = Tag.objects.filter(note__user=request.user).distinct()
    return render(request, 'note_list.html', {'notes': notes, 'tags': all_tags, 'page_title': 'Archived Notes'})


@login_required
def notes_by_tag(request, tag_name):
    tag = get_object_or_404(Tag, name=tag_name)
    notes = Note.objects.filter(user=request.user, tags=tag, is_archived=False).order_by('-last_updated')
    all_tags = Tag.objects.filter(note__user=request.user).distinct()
    return render(request, 'note_list.html',
                  {'notes': notes, 'tags': all_tags, 'page_title': f'Notes Tagged: {tag_name}'})


@login_required
def create_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()

            tag_names = form.cleaned_data['tag_input'].split(',')
            for name in tag_names:
                name = name.strip()
                if name:
                    tag, created = Tag.objects.get_or_create(name=name)
                    note.tags.add(tag)
            return redirect('home')
    else:
        form = NoteForm()
    return render(request, 'note_form.html', {'form': form, 'title': 'Create New Note'})


@login_required
def edit_note(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    current_tags = ", ".join([t.name for t in note.tags.all()])

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            note = form.save()
            note.tags.clear()
            tag_names = form.cleaned_data['tag_input'].split(',')
            for name in tag_names:
                name = name.strip()
                if name:
                    tag, created = Tag.objects.get_or_create(name=name)
                    note.tags.add(tag)
            return redirect('home')
    else:
        form = NoteForm(instance=note, initial={'tag_input': current_tags})

    return render(request, 'note_form.html', {'form': form, 'note': note, 'title': 'Edit Note'})


@login_required
def archive_note_action(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    note.is_archived = True
    note.save()
    return redirect('home')


@login_required
def unarchive_note_action(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    note.is_archived = False
    note.save()
    return redirect('archived_notes')


@login_required
def delete_note(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    if request.method == 'POST':
        note.delete()
        return redirect('home')
    return render(request, 'delete_confirm.html', {'note': note})


@login_required
def settings_view(request):
    return render(request, 'settings.html')