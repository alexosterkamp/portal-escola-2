from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm


def contact_view(request):
    """View para a página de contato."""
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Sua mensagem foi enviada com sucesso! Entraremos em contato em breve.')
            return redirect('contact:contact')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = ContactForm()
    
    context = {
        'form': form,
        'page_title': 'Contato',
        'meta_description': 'Entre em contato com a Escola do Legislativo Deputado Lício Mauro da Silveira - ALESC'
    }
    
    return render(request, 'contact/contact.html', context)
