from django.db import models


class Usuario(models.Model):
    nome = models.CharField("Nome", max_length=100)
    email = models.EmailField("E-mail", unique=True)

    class Meta:
        verbose_name = "Usuário"
        verbose_name_plural = "Usuários"
        ordering = ["id"]

    def __str__(self) -> str:
        return f"{self.nome} ({self.email})"