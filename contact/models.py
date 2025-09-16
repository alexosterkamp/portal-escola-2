from django.db import models
from django.utils import timezone


class Contact(models.Model):
    """Modelo para armazenar os contatos enviados através do formulário."""
    
    name = models.CharField(max_length=100, verbose_name="Nome")
    email = models.EmailField(verbose_name="E-mail")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Telefone")
    subject = models.CharField(max_length=200, verbose_name="Assunto")
    message = models.TextField(verbose_name="Mensagem")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Data de envio")
    
    class Meta:
        verbose_name = "Contato"
        verbose_name_plural = "Contatos"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
