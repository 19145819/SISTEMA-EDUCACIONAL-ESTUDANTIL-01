from django.db import migrations


def criar_usuarios_iniciais(apps, schema_editor):
    Usuario = apps.get_model("usuarios", "Usuario")
    Usuario.objects.get_or_create(
        email="carlos@email.com",
        defaults={"nome": "Carlos"},
    )
    Usuario.objects.get_or_create(
        email="joao@email.com",
        defaults={"nome": "João"},
    )


class Migration(migrations.Migration):
    dependencies = [
        ("usuarios", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(criar_usuarios_iniciais),
    ]