from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from .models import Instructor, Section, Course, Semester, Student, Registration
from .forms import InstructorForm, SectionForm, CourseForm, SemesterForm, StudentForm, RegistrationForm
from .utils import PageLinksMixin


class InstructorList(LoginRequiredMixin, PermissionRequiredMixin, PageLinksMixin, ListView):
    model = Instructor
    paginate_by = 25
    permission_required = 'course_info.view_instructor'


class StudentList(LoginRequiredMixin, PermissionRequiredMixin, PageLinksMixin, ListView):
    model = Student
    paginate_by = 25
    permission_required = 'course_info.view_student'


class SectionList(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Section
    permission_required = 'course_info.view_section'


class CourseList(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Course
    permission_required = 'course_info.view_course'


class SemesterList(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Semester
    permission_required = 'course_info.view_semester'


class RegistrationList(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Registration
    permission_required = 'course_info.view_registration'


class InstructorDetail(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Instructor
    permission_required = 'course_info.view_instructor'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        instructor = self.get_object()
        context['section_list'] = instructor.sections.all()
        return context


class SectionDetail(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Section
    permission_required = 'course_info.view_section'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        section = self.get_object()
        context['semester'] = section.semester
        context['course'] = section.course
        context['instructor'] = section.instructor
        context['registration_list'] = section.registrations.all()
        return context


class CourseDetail(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Course
    permission_required = 'course_info.view_course'


class SemesterDetail(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Semester
    permission_required = 'course_info.view_semester'


class StudentDetail(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Student
    permission_required = 'course_info.view_student'


class RegistrationDetail(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Registration
    permission_required = 'course_info.view_registration'


class InstructorCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    form_class = InstructorForm
    model = Instructor
    permission_required = 'course_info.add_instructor'


class SectionCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    form_class = SectionForm
    model = Section
    permission_required = 'course_info.add_section'


class CourseCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    form_class = CourseForm
    model = Course
    permission_required = 'course_info.add_course'


class SemesterCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    form_class = SemesterForm
    model = Semester
    permission_required = 'course_info.add_semester'


class StudentCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    form_class = StudentForm
    model = Student
    permission_required = 'course_info.add_student'


class RegistrationCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    form_class = RegistrationForm
    model = Registration
    permission_required = 'course_info.add_registration'


class InstructorUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    form_class = InstructorForm
    model = Instructor
    template_name = 'course_info/instructor_form_update.html'
    permission_required = 'course_info.change_instructor'


class SectionUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    form_class = SectionForm
    model = Section
    template_name = 'course_info/section_form_update.html'
    permission_required = 'course_info.change_section'


class CourseUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    form_class = CourseForm
    model = Course
    template_name = 'course_info/course_form_update.html'
    permission_required = 'course_info.change_course'


class SemesterUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    form_class = SemesterForm
    model = Semester
    template_name = 'course_info/semester_form_update.html'
    permission_required = 'course_info.change_semester'


class StudentUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    form_class = StudentForm
    model = Student
    template_name = 'course_info/student_form_update.html'
    permission_required = 'course_info.change_student'


class RegistrationUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    form_class = RegistrationForm
    model = Registration
    template_name = 'course_info/registration_form_update.html'
    permission_required = 'course_info.change_registration'


class RegistrationDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Registration
    success_url = reverse_lazy('course_info_registration_list_url_pattern')
    permission_required = 'course_info.delete_registration'


class InstructorDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Instructor
    success_url = reverse_lazy('course_info_instructor_list_url_pattern')
    permission_required = 'course_info.delete_instructor'

    def get(self, request, pk):
        instructor = get_object_or_404(Instructor, pk=pk)
        sections = instructor.sections.all()
        if sections.count() > 0:
            return render(
                request,
                'course_info/instructor_refuse_delete.html',
                {'instructor': instructor, 'sections': sections}
            )
        else:
            return render(
                request,
                'course_info/instructor_confirm_delete.html',
                {'instructor': instructor}
            )


class SectionDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Section
    success_url = reverse_lazy('course_info_section_list_url_pattern')
    permission_required = 'course_info.delete_section'

    def get(self, request, pk):
        section = get_object_or_404(Section, pk=pk)
        registrations = section.registrations.all()
        if registrations.count() > 0:
            return render(
                request,
                'course_info/section_refuse_delete.html',
                {'section': section, 'registrations': registrations}
            )
        else:
            return render(
                request,
                'course_info/section_confirm_delete.html',
                {'section': section}
            )


class CourseDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Course
    success_url = reverse_lazy('course_info_course_list_url_pattern')
    permission_required = 'course_info.delete_course'

    def get(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        sections = course.sections.all()
        if sections.count() > 0:
            return render(
                request,
                'course_info/course_refuse_delete.html',
                {'course': course, 'sections': sections}
            )
        else:
            return render(
                request,
                'course_info/course_confirm_delete.html',
                {'course': course}
            )


class SemesterDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Semester
    success_url = reverse_lazy('course_info_semester_list_url_pattern')
    permission_required = 'course_info.delete_semester'

    def get(self, request, pk):
        semester = get_object_or_404(Semester, pk=pk)
        sections = semester.sections.all()
        if sections.count() > 0:
            return render(
                request,
                'course_info/semester_refuse_delete.html',
                {'semester': semester, 'sections': sections}
            )
        else:
            return render(
                request,
                'course_info/semester_confirm_delete.html',
                {'semester': semester}
            )


class StudentDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Student
    success_url = reverse_lazy('course_info_student_list_url_pattern')
    permission_required = 'course_info.delete_student'

    def get(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        registrations = student.registrations.all()
        if registrations.count() > 0:
            return render(
                request,
                'course_info/student_refuse_delete.html',
                {'student': student, 'registrations': registrations}
            )
        else:
            return render(
                request,
                'course_info/student_confirm_delete.html',
                {'student': student}
            )


def section_detail_view(request, pk):
    section = get_object_or_404(Section, pk=pk)
    context = {
        'section': section,
    }
    return render(request, 'course_info/section_detail.html', context)


def course_detail_view(request, pk):
    course = get_object_or_404(Course, pk=pk)
    context = {
        'course': course,
    }
    return render(request, 'course_info/course_detail.html', context)


def semester_detail_view(request, pk):
    semester = get_object_or_404(Semester, pk=pk)
    context = {
        'semester': semester,
    }
    return render(request, 'course_info/semester_detail.html', context)


def registration_detail_view(request, pk):
    registration = get_object_or_404(Registration, pk=pk)
    context = {
        'registration': registration,
    }
    return render(request, 'course_info/registration_detail.html', context)


