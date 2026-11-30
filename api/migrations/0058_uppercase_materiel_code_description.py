from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0057_utilisateur_last_activity'),
    ]

    operations = [
        migrations.RunSQL(
            sql="""
                UPDATE api_materiel
                SET
                    description = UPPER(description),
                    code = UPPER(code)
                WHERE description IS NOT NULL OR code IS NOT NULL;
            """,
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]
