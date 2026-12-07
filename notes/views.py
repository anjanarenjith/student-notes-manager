
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import Note
from .forms import NoteForm


# User Registration
def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('note_list')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})


# Display Notes with Search and Subject Filter
@login_required
def note_list(request):

    notes = Note.objects.filter(owner=request.user)

    # Search notes by title or content
    search_query = request.GET.get('search', '')

    if search_query:
        notes = notes.filter(
            Q(title__icontains=search_query) |
            Q(content__icontains=search_query)
        )

    # Filter notes by subject
    selected_subject = request.GET.get('subject', '')

    if selected_subject:
        notes = notes.filter(subject=selected_subject)

    # Show newest notes first
    notes = notes.order_by('-created_at')

    # Get subjects belonging to the logged-in user
    subjects = Note.objects.filter(
        owner=request.user
    ).values_list('subject', flat=True).distinct()

    context = {
        'notes': notes,
        'subjects': subjects,
        'search_query': search_query,
        'selected_subject': selected_subject,
    }

    return render(request, 'notes/note_list.html', context)


# Add New Note
@login_required
def note_create(request):

    if request.method == 'POST':
        form = NoteForm(request.POST)

        if form.is_valid():
            note = form.save(commit=False)
            note.owner = request.user
            note.save()

            messages.success(request, 'Note added successfully!')

            return redirect('note_list')

    else:
        form = NoteForm()

    return render(request, 'notes/note_form.html', {'form': form})


# View Note Details
@login_required
def note_detail(request, pk):

    note = get_object_or_404(
        Note,
        pk=pk,
        owner=request.user
    )

    return render(
        request,
        'notes/note_detail.html',
        {'note': note}
    )


# Edit Note
@login_required
def note_update(request, pk):

    note = get_object_or_404(
        Note,
        pk=pk,
        owner=request.user
    )

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()

            messages.success(request, 'Note updated successfully!')

            return redirect('note_detail', pk=note.pk)

    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/note_form.html', {'form': form})


# Delete Note
@login_required
def note_delete(request, pk):

    note = get_object_or_404(
        Note,
        pk=pk,
        owner=request.user
    )

    if request.method == 'POST':
        note.delete()

        messages.success(request, 'Note deleted successfully!')

        return redirect('note_list')

    return render(
        request,
        'notes/note_confirm_delete.html',
        {'note': note}
    )
