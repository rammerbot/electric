from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, TemplateView
from .models import Project, Service, ContactMessage, Review
from .forms import ContactForm
from django.contrib import messages
from django.urls import reverse_lazy

# Create your views here.
class HomePageView(TemplateView):
    template_name = 'home/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['projects'] = Project.objects.all().order_by('-created_at')[:10]
        context['services'] = Service.objects.all().order_by('-created_at')[:3]
        context['reviews'] = Review.objects.all().order_by('-created_at')[:3]
        context['form'] = ContactForm()  # Agrega el formulario vacío al contexto
        return context
    
    def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Gracias por contactarnos! Te responderemos pronto.')
            return redirect(reverse_lazy('home:home'))  # Asegúrate de que 'home' es el nombre de tu URL
        
        # Si el formulario no es válido, renderiza de nuevo con errores
        context = self.get_context_data()
        context['form'] = form  # Formulario con errores
        return render(request, self.template_name, context)
    
    # Esto permite que la vista maneje tanto GET como POST
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)