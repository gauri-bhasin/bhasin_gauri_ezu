from django.shortcuts import redirect, render


class ObjectCreateMixin:
    form_class = None
    template_name = None

    def get(self, request):
        context = {
            'form': self.form_class(),
        }
        return render(request, self.template_name, context)

    def post(self, request):
        bound_form = self.form_class(request.POST)
        if bound_form.is_valid():
            new_object = bound_form.save()
            return redirect(new_object)
        else:
            context = {
                'form': bound_form,
            }
            return render(request, self.template_name, context)