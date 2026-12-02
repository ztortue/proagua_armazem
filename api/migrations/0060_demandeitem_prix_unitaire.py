import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0059_mouvement_prix_unitaire'),
    ]

    operations = [
        migrations.AddField(
            model_name='demandeitem',
            name='prix_unitaire',
            field=models.DecimalField(
                blank=True,
                decimal_places=2,
                max_digits=12,
                null=True,
                validators=[django.core.validators.MinValueValidator(0)],
                verbose_name='Preço Unitário',
            ),
        ),
    ]
