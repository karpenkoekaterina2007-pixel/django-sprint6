from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('blog', '0007_alter_post_options'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='category',
            options={
                'ordering': ('created_at', 'pk'),
                'verbose_name': 'категория',
                'verbose_name_plural': 'Категории',
            },
        ),
        migrations.AlterModelOptions(
            name='location',
            options={
                'ordering': ('created_at', 'pk'),
                'verbose_name': 'местоположение',
                'verbose_name_plural': 'Местоположения',
            },
        ),
        migrations.AlterField(
            model_name='category',
            name='id',
            field=models.BigAutoField(
                primary_key=True, serialize=False,
                verbose_name='Идентификатор',
            ),
        ),
        migrations.AlterField(
            model_name='comment',
            name='id',
            field=models.BigAutoField(
                primary_key=True, serialize=False,
                verbose_name='Идентификатор',
            ),
        ),
        migrations.AlterField(
            model_name='location',
            name='id',
            field=models.BigAutoField(
                primary_key=True, serialize=False,
                verbose_name='Идентификатор',
            ),
        ),
        migrations.AlterField(
            model_name='post',
            name='id',
            field=models.BigAutoField(
                primary_key=True, serialize=False,
                verbose_name='Идентификатор',
            ),
        ),
    ]
