from django.db import models
from django.urls import reverse
from mptt.models import MPTTModel, TreeForeignKey


class Level(MPTTModel):
    name = models.CharField(max_length=50,
                            unique=True,
                            verbose_name='Название')
    parent = TreeForeignKey('self',
                            on_delete=models.PROTECT,
                            null=True,
                            blank=True,
                            related_name='children',
                            db_index=True,
                            verbose_name='Родитель')
    slug = models.SlugField()

    class MPTTMeta:
        order_insertion_by = ['name']

    class Meta:
        unique_together = [['parent', 'slug']]
        verbose_name = 'Уровень'
        verbose_name_plural = 'Уровни'

    def get_absolute_url(self):
        return reverse('TreeMenu:index', args=[str(self.slug)])

    def __str__(self):
        return self.name
