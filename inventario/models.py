from django.db import models

class Categoria(models.Model):
    nombre      = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    creado      = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nombre']
        verbose_name_plural = 'Categorías'

    def __str__(self):
        return self.nombre

    def total_productos(self):
        return self.producto_set.count()


class Producto(models.Model):
    nombre       = models.CharField(max_length=200)
    descripcion  = models.TextField(blank=True)
    precio       = models.DecimalField(max_digits=10, decimal_places=2)
    stock        = models.IntegerField(default=0)
    stock_minimo = models.IntegerField(default=5)
    categoria    = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)
    creado       = models.DateTimeField(auto_now_add=True)
    actualizado  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

    def bajo_stock(self):
        return self.stock <= self.stock_minimo


class MovimientoInventario(models.Model):
    ENTRADA = 'entrada'
    SALIDA  = 'salida'
    TIPO_CHOICES = [(ENTRADA, 'Entrada'), (SALIDA, 'Salida')]

    producto      = models.ForeignKey(Producto, on_delete=models.CASCADE)
    tipo          = models.CharField(max_length=10, choices=TIPO_CHOICES)
    cantidad      = models.PositiveIntegerField()
    observaciones = models.TextField(blank=True)
    fecha         = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha']

    def __str__(self):
        return f"{self.tipo} - {self.producto} ({self.cantidad})"
