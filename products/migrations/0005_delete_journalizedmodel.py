# Generated manually on 2026-05-22

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('orders', '0003_detach_order_from_journalizedmodel'),
        ('products', '0004_detach_product_from_journalizedmodel'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql=(
                        'DROP TABLE IF EXISTS '
                        'products_journalizedmodel CASCADE'
                    ),
                    reverse_sql=migrations.RunSQL.noop,
                ),
            ],
            state_operations=[
                migrations.DeleteModel(
                    name='JournalizedModel',
                ),
            ],
        ),
    ]
