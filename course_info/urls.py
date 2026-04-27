from django.urls import path

from .views import (
    InstructorList, InstructorDetail, InstructorCreate, InstructorUpdate, InstructorDelete,
    SectionList, SectionDetail, SectionCreate, SectionUpdate, SectionDelete,
    CourseList, CourseDetail, CourseCreate, CourseUpdate, CourseDelete,
    SemesterList, SemesterDetail, SemesterCreate, SemesterUpdate, SemesterDelete,
    StudentList, StudentDetail, StudentCreate, StudentUpdate, StudentDelete,
    RegistrationList, RegistrationDetail, RegistrationCreate, RegistrationUpdate, RegistrationDelete,
)

urlpatterns = [
    path('instructor/', InstructorList.as_view(), name='course_info_instructor_list_url_pattern'),
    path('instructor/<int:pk>/', InstructorDetail.as_view(), name='course_info_instructor_detail_url_pattern'),
    path('instructor/create/', InstructorCreate.as_view(), name='course_info_instructor_create_url_pattern'),
    path('instructor/<int:pk>/update/', InstructorUpdate.as_view(), name='course_info_instructor_update_url_pattern'),
    path('instructor/<int:pk>/delete/', InstructorDelete.as_view(), name='course_info_instructor_delete_url_pattern'),

    path('section/', SectionList.as_view(), name='course_info_section_list_url_pattern'),
    path('section/<int:pk>/', SectionDetail.as_view(), name='course_info_section_detail_url_pattern'),
    path('section/create/', SectionCreate.as_view(), name='course_info_section_create_url_pattern'),
    path('section/<int:pk>/update/', SectionUpdate.as_view(), name='course_info_section_update_url_pattern'),
    path('section/<int:pk>/delete/', SectionDelete.as_view(), name='course_info_section_delete_url_pattern'),

    path('course/', CourseList.as_view(), name='course_info_course_list_url_pattern'),
    path('course/<int:pk>/', CourseDetail.as_view(), name='course_info_course_detail_url_pattern'),
    path('course/create/', CourseCreate.as_view(), name='course_info_course_create_url_pattern'),
    path('course/<int:pk>/update/', CourseUpdate.as_view(), name='course_info_course_update_url_pattern'),
    path('course/<int:pk>/delete/', CourseDelete.as_view(), name='course_info_course_delete_url_pattern'),

    path('semester/', SemesterList.as_view(), name='course_info_semester_list_url_pattern'),
    path('semester/<int:pk>/', SemesterDetail.as_view(), name='course_info_semester_detail_url_pattern'),
    path('semester/create/', SemesterCreate.as_view(), name='course_info_semester_create_url_pattern'),
    path('semester/<int:pk>/update/', SemesterUpdate.as_view(), name='course_info_semester_update_url_pattern'),
    path('semester/<int:pk>/delete/', SemesterDelete.as_view(), name='course_info_semester_delete_url_pattern'),

    path('student/', StudentList.as_view(), name='course_info_student_list_url_pattern'),
    path('student/<int:pk>/', StudentDetail.as_view(), name='course_info_student_detail_url_pattern'),
    path('student/create/', StudentCreate.as_view(), name='course_info_student_create_url_pattern'),
    path('student/<int:pk>/update/', StudentUpdate.as_view(), name='course_info_student_update_url_pattern'),
    path('student/<int:pk>/delete/', StudentDelete.as_view(), name='course_info_student_delete_url_pattern'),

    path('registration/', RegistrationList.as_view(), name='course_info_registration_list_url_pattern'),
    path('registration/<int:pk>/', RegistrationDetail.as_view(), name='course_info_registration_detail_url_pattern'),
    path('registration/create/', RegistrationCreate.as_view(), name='course_info_registration_create_url_pattern'),
    path('registration/<int:pk>/update/', RegistrationUpdate.as_view(), name='course_info_registration_update_url_pattern'),
    path('registration/<int:pk>/delete/', RegistrationDelete.as_view(), name='course_info_registration_delete_url_pattern'),
]
