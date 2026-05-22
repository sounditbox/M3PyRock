# Generated manually on 2026-05-22

import django.db.models.deletion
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
        ('products', '0003_alter_category_parent'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql=[
                        (
                            'ALTER TABLE products_product '
                            'ADD COLUMN created_at timestamp with time zone'
                        ),
                        (
                            'ALTER TABLE products_product '
                            'ADD COLUMN updated_at timestamp with time zone'
                        ),
                        (
                            'ALTER TABLE products_product '
                            'ADD COLUMN stock integer NOT NULL DEFAULT 0'
                        ),
                        (
                            'ALTER TABLE products_product '
                            'ADD CONSTRAINT '
                            'products_product_stock_nonnegative '
                            'CHECK (stock >= 0)'
                        ),
                        (
                            'UPDATE products_product AS product '
                            'SET created_at = journal.created_at, '
                            'updated_at = journal.updated_at '
                            'FROM products_journalizedmodel AS journal '
                            'WHERE product.journalizedmodel_ptr_id '
                            '= journal.id'
                        ),
                        (
                            'UPDATE products_product '
                            'SET created_at = CURRENT_TIMESTAMP '
                            'WHERE created_at IS NULL'
                        ),
                        (
                            'UPDATE products_product '
                            'SET updated_at = CURRENT_TIMESTAMP '
                            'WHERE updated_at IS NULL'
                        ),
                        (
                            'ALTER TABLE products_product '
                            'ALTER COLUMN created_at SET NOT NULL'
                        ),
                        (
                            'ALTER TABLE products_product '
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
                                AND tc.table_name = 'products_product'
                                AND kcu.column_name = 'journalizedmodel_ptr_id'
                            LIMIT 1;

                            IF constraint_name IS NOT NULL THEN
                                EXECUTE format('ALTER TABLE products_product '
                                    'DROP CONSTRAINT %I', constraint_name);
                            END IF;
                        END $$;
                        """,
                        (
                            'ALTER TABLE products_product '
                            'RENAME COLUMN journalizedmodel_ptr_id TO id'
                        ),
                        (
                            'CREATE SEQUENCE IF NOT EXISTS '
                            'products_product_id_seq OWNED BY '
                            'products_product.id'
                        ),
                        (
                            "SELECT setval('products_product_id_seq', "
                            'COALESCE((SELECT MAX(id) FROM '
                            'products_product), 1), '
                            "(SELECT COUNT(*) FROM products_product) > 0)"
                        ),
                        (
                            'ALTER TABLE products_product '
                            'ALTER COLUMN id SET DEFAULT '
                            "nextval('products_product_id_seq')"
                        ),
                    ],
                    reverse_sql=migrations.RunSQL.noop,
                ),
            ],
            state_operations=[
                migrations.RemoveField(
                    model_name='product',
                    name='journalizedmodel_ptr',
                ),
                AlterModelBases(
                    name='Product',
                    bases=(models.Model,),
                ),
                migrations.AddField(
                    model_name='product',
                    name='created_at',
                    field=models.DateTimeField(
                        auto_now_add=True,
                        default=django.utils.timezone.now,
                    ),
                    preserve_default=False,
                ),
                migrations.AddField(
                    model_name='product',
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
                    model_name='product',
                    name='stock',
                    field=models.PositiveIntegerField(default=0),
                ),
                migrations.AddField(
                    model_name='product',
                    name='updated_at',
                    field=models.DateTimeField(auto_now=True),
                ),
            ],
        ),
        migrations.AlterField(
            model_name='product',
            name='category',
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='products',
                to='products.category',
            ),
        ),
    ]
