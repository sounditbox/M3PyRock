# Generated manually on 2026-05-22

import django.utils.timezone
from django.db import migrations, models
from django.db.migrations.operations.base import Operation


class AlterModelBases(Operation):
    reduces_to_sql = False
    reversible = True

    def __init__(self, name, bases):
        self.name = name
        self.name_lower = name.lower()
        self.bases = bases

    def state_forwards(self, app_label, state):
        state.models[app_label, self.name_lower].bases = self.bases
        state.reload_model(app_label, self.name_lower, delay=True)

    def database_forwards(
        self, app_label, schema_editor, from_state, to_state
    ):
        pass

    def database_backwards(
        self, app_label, schema_editor, from_state, to_state
    ):
        pass

    def describe(self):
        return f'Alter {self.name} bases'


class Migration(migrations.Migration):

    dependencies = [
        ('orders', '0002_initial'),
        ('products', '0004_detach_product_from_journalizedmodel'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql=[
                        (
                            'ALTER TABLE orders_order '
                            'ADD COLUMN created_at timestamp with time zone'
                        ),
                        (
                            'ALTER TABLE orders_order '
                            'ADD COLUMN updated_at timestamp with time zone'
                        ),
                        (
                            'UPDATE orders_order AS order_table '
                            'SET created_at = journal.created_at, '
                            'updated_at = journal.updated_at '
                            'FROM products_journalizedmodel AS journal '
                            'WHERE order_table.journalizedmodel_ptr_id '
                            '= journal.id'
                        ),
                        (
                            'UPDATE orders_order '
                            'SET created_at = CURRENT_TIMESTAMP '
                            'WHERE created_at IS NULL'
                        ),
                        (
                            'UPDATE orders_order '
                            'SET updated_at = CURRENT_TIMESTAMP '
                            'WHERE updated_at IS NULL'
                        ),
                        (
                            'ALTER TABLE orders_order '
                            'ALTER COLUMN created_at SET NOT NULL'
                        ),
                        (
                            'ALTER TABLE orders_order '
                            'ALTER COLUMN updated_at SET NOT NULL'
                        ),
                        """
                        DO $$
                        DECLARE
                            constraint_name text;
                        BEGIN
                            SELECT tc.constraint_name
                            INTO constraint_name
                            FROM information_schema.table_constraints AS tc
                            JOIN information_schema.key_column_usage AS kcu
                                ON tc.constraint_name = kcu.constraint_name
                                AND tc.table_schema = kcu.table_schema
                            WHERE tc.constraint_type = 'FOREIGN KEY'
                                AND tc.table_schema = current_schema()
                                AND tc.table_name = 'orders_order'
                                AND kcu.column_name = 'journalizedmodel_ptr_id'
                            LIMIT 1;

                            IF constraint_name IS NOT NULL THEN
                                EXECUTE format('ALTER TABLE orders_order '
                                    'DROP CONSTRAINT %I', constraint_name);
                            END IF;
                        END $$;
                        """,
                        (
                            'ALTER TABLE orders_order '
                            'RENAME COLUMN journalizedmodel_ptr_id TO id'
                        ),
                        (
                            'CREATE SEQUENCE IF NOT EXISTS '
                            'orders_order_id_seq OWNED BY orders_order.id'
                        ),
                        (
                            "SELECT setval('orders_order_id_seq', "
                            "COALESCE((SELECT MAX(id) FROM orders_order), 1), "
                            "(SELECT COUNT(*) FROM orders_order) > 0)"
                        ),
                        (
                            'ALTER TABLE orders_order '
                            'ALTER COLUMN id SET DEFAULT '
                            "nextval('orders_order_id_seq')"
                        ),
                    ],
                    reverse_sql=migrations.RunSQL.noop,
                ),
            ],
            state_operations=[
                migrations.RemoveField(
                    model_name='order',
                    name='journalizedmodel_ptr',
                ),
                AlterModelBases(
                    name='Order',
                    bases=(models.Model,),
                ),
                migrations.AddField(
                    model_name='order',
                    name='created_at',
                    field=models.DateTimeField(
                        auto_now_add=True,
                        default=django.utils.timezone.now,
                    ),
                    preserve_default=False,
                ),
                migrations.AddField(
                    model_name='order',
                    name='id',
                    field=models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name=(
                            'ID'
                        ),
                    ),
                ),
                migrations.AddField(
                    model_name='order',
                    name='updated_at',
                    field=models.DateTimeField(auto_now=True),
                ),
            ],
        ),
    ]
