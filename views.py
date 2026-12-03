from django.shortcuts import get_object_or_404, render
from .forms import TemporaryResumeForm
from .models import Resume


def resume_builder(request):
    form = TemporaryResumeForm(request.POST or None)
    resume = None
    if request.method == "POST" and form.is_valid():
        resume = form.cleaned_data.copy()
        resume["skills"] = [
            skill.strip()
            for skill in resume["skills"].split(",")
            if skill.strip()
        ]
        resume["experience_bullets"] = [
            line.strip()
            for line in resume["experience_bullets"].splitlines()
            if line.strip()
        ]
    return render(request, "resumes/builder.html", {
        "form": form,
        "resume": resume,
    })


def resume_preview(request, pk):
    resume = get_object_or_404(Resume, pk=pk)
    return render(request, "resumes/preview.html", {"resume": resume})