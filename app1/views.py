from django.shortcuts import render
from django.shortcuts import render, redirect
from app1.models import Student
from app1.forms import StudentForm
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView
from django.urls import reverse_lazy

class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = 'student_list.html'
    context_object_name = 'students'

    def get_queryset(self):
        return Student.objects.filter(
            teacher=self.request.user
        )
class AddStudentView(LoginRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'add_student.html'
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        form.instance.teacher = self.request.user
        return super().form_valid(form)

    def form_invalid(self, form):
        print("FORM INVALID")
        print(form.errors)
        return super().form_invalid(form)