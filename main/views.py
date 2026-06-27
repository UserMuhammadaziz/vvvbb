from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, TemplateView, RedirectView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.db.models import Q
from .models import Maqola

class MaqolaList(ListView):
    model = Maqola
    template_name = 'royxat.html'
    context_object_name = 'maqolalar'
    paginate_by = 1

    def get_queryset(self):
        queryset = Maqola.objects.filter(chop_etilgan=True)
        
        # Qidiruv
        q = self.request.GET.get('q', '')
        if q:
            queryset = queryset.filter(
                Q(sarlavha__icontains=q) | Q(muallif__icontains=q)
            )
        
        # Sort — URL dan "sort" parametrini olamiz, default "-sana"
        sort = self.request.GET.get('sort', '-sana')
        allowed_sorts = ['sarlavha', '-sarlavha', 'sana', '-sana']
        if sort in allowed_sorts:
            queryset = queryset.order_by(sort)
        else:
            queryset = queryset.order_by('-sana')
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jami'] = self.get_queryset().count()
        context['sarlavha'] = 'Barcha maqolalar'
        context['q'] = self.request.GET.get('q', '')
        context['sort'] = self.request.GET.get('sort', '-sana')  # Templatega sort holatini uzatish
        return context


class MaqolaDetail(DetailView):
    model = Maqola
    template_name = 'detail.html'
    context_object_name = 'maqola'

class MaqolaCreate(CreateView):
    model = Maqola
    template_name = 'maqola_form.html'
    fields = ['sarlavha', 'muallif', 'matn', 'chop_etilgan']
    success_url = reverse_lazy('royxat')

class MaqolaUpdate(UpdateView):
    model = Maqola
    template_name = 'maqola_form.html'
    fields = ['sarlavha', 'muallif', 'matn', 'chop_etilgan']
    success_url = reverse_lazy('royxat')

class MaqolaDelete(DeleteView):
    model = Maqola
    template_name = 'maqola_confirm_delete.html'
    success_url = reverse_lazy('royxat')

class BizHaqimizda(TemplateView):
    template_name = 'about.html'

class EskiBlog(RedirectView):
    pattern_name = 'royxat'