import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0058_uppercase_materiel_code_description'),
    ]

    operations = [
        migrations.AddField(
            model_name='mouvement',
            name='prix_unitaire',
            field=models.DecimalField(
                blank=True,
                decimal_places=2,
                max_digits=12,
                null=True,
                validators=[django.core.validators.MinValueValidator(0)],
                verbose_name='Preço Unitário de Entrada',
            ),
        ),
    ]
