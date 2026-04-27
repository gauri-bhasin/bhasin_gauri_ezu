from django.shortcuts import redirect


def redirect_root_view(request):
    return redirect('course_info_section_list_url_pattern')