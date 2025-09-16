from django.db import models
<<<<<<< HEAD

# Create your models here.
=======
from django.utils import timezone

class News(models.Model):
    title = models.CharField("Título", max_length=160)
    summary = models.TextField("Resumo", blank=True)
    # Texto completo da notícia
    body = models.TextField("Texto", blank=True)
    # Foto principal (opcional)
    image = models.ImageField("Foto", upload_to="news/", blank=True, null=True)
    # (opcional) link de origem
    url = models.URLField("URL de origem", blank=True, null=True)
    # data de publicação interna (padrão: agora)
    published_at = models.DateTimeField("Publicado em", default=timezone.now)
    is_active = models.BooleanField("Ativa", default=True)

    class Meta:
        ordering = ["-published_at"]
        verbose_name = "Notícia"
        verbose_name_plural = "Notícias"

    def __str__(self):
        return self.title
>>>>>>> 28da568 (versão 2)
