"""
Comando de gestión para poblar la base de datos con datos de ejemplo.
Uso: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from decimal import Decimal


class Command(BaseCommand):
    help = 'Crea datos de ejemplo para PowerRent'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creando datos de ejemplo...')

        from usuarios.models import Usuario
        from equipos.models import Categoria, Equipo

        # Crear superusuario admin
        if not Usuario.objects.filter(username='admin').exists():
            admin = Usuario.objects.create_superuser(
                username='admin',
                email='admin@powerrent.co',
                password='admin123',
                first_name='Administrador',
                last_name='PowerRent',
                tipo_usuario=Usuario.TipoUsuario.ADMINISTRADOR,
            )
            self.stdout.write(self.style.SUCCESS(f'Admin creado: admin / admin123'))

        # Crear cliente de prueba
        if not Usuario.objects.filter(username='cliente1').exists():
            cliente = Usuario.objects.create_user(
                username='cliente1',
                email='cliente1@test.com',
                password='cliente123',
                first_name='Carlos',
                last_name='Ramírez',
                tipo_usuario=Usuario.TipoUsuario.CLIENTE,
                telefono='+57 300 123 4567',
                ciudad='Bogotá',
            )
            self.stdout.write(self.style.SUCCESS(f'Cliente creado: cliente1 / cliente123'))

        # Crear categorías
        categorias_data = [
            ('Herramientas Eléctricas', 'Taladros, sierras, lijadoras y más', 1),
            ('Compactación', 'Placas compactadoras, apisonadoras', 2),
            ('Mezcla y Concreto', 'Mezcladoras, concreteras, vibradoras', 3),
            ('Elevación y Andamios', 'Andamios, escaleras, elevadores', 4),
            ('Corte y Demolición', 'Cortadoras, martillos demoledores, pulidoras', 5),
            ('Bombeo', 'Bombas de agua, motobombas', 6),
        ]

        categorias = {}
        for nombre, descripcion, orden in categorias_data:
            cat, created = Categoria.objects.get_or_create(
                nombre=nombre,
                defaults={'descripcion': descripcion, 'orden': orden}
            )
            categorias[nombre] = cat
            if created:
                self.stdout.write(f'  Categoría: {nombre}')

        # Crear equipos
        equipos_data = [
            {
                'nombre': 'Taladro Percutor Bosch GSB 550',
                'descripcion': 'Taladro percutor profesional de 550W ideal para trabajos en mampostería, madera y metal. Con control de velocidad variable y función de percusión.',
                'categoria': 'Herramientas Eléctricas',
                'codigo_interno': 'TAL-001',
                'marca': 'Bosch',
                'modelo': 'GSB 550',
                'precio_por_dia': Decimal('25000'),
                'precio_por_semana': Decimal('150000'),
                'precio_por_mes': Decimal('500000'),
                'deposito_garantia': Decimal('50000'),
                'especificaciones': {'Potencia': '550W', 'Voltaje': '120V', 'Velocidad': '0-2800 RPM', 'Peso': '1.8 kg'},
            },
            {
                'nombre': 'Sierra Circular DeWalt DWE575',
                'descripcion': 'Sierra circular de 7-1/4" con motor de 15 amperios. Perfecta para cortes precisos en madera, OSB y MDF.',
                'categoria': 'Herramientas Eléctricas',
                'codigo_interno': 'SCI-001',
                'marca': 'DeWalt',
                'modelo': 'DWE575',
                'precio_por_dia': Decimal('35000'),
                'precio_por_semana': Decimal('210000'),
                'precio_por_mes': Decimal('700000'),
                'deposito_garantia': Decimal('80000'),
                'especificaciones': {'Potencia': '1800W', 'Diámetro disco': '7-1/4"', 'Profundidad de corte': '65mm', 'RPM': '5200'},
            },
            {
                'nombre': 'Placa Compactadora Mikasa MVC-F70',
                'descripcion': 'Placa compactadora reversible de 70cm para compactación de suelos granulares y cohesivos. Motor Honda GX160.',
                'categoria': 'Compactación',
                'codigo_interno': 'COM-001',
                'marca': 'Mikasa',
                'modelo': 'MVC-F70',
                'precio_por_dia': Decimal('120000'),
                'precio_por_semana': Decimal('720000'),
                'precio_por_mes': Decimal('2400000'),
                'deposito_garantia': Decimal('500000'),
                'especificaciones': {'Motor': 'Honda GX160', 'Anchura': '700mm', 'Fuerza de compactación': '22 kN', 'Combustible': 'Gasolina'},
            },
            {
                'nombre': 'Mezcladora de Concreto 1 Saco',
                'descripcion': 'Mezcladora eléctrica de tambor para 1 saco de cemento. Ideal para obras pequeñas y medianas.',
                'categoria': 'Mezcla y Concreto',
                'codigo_interno': 'MEZ-001',
                'marca': 'Cipsa',
                'modelo': 'CM-1',
                'precio_por_dia': Decimal('80000'),
                'precio_por_semana': Decimal('480000'),
                'precio_por_mes': Decimal('1600000'),
                'deposito_garantia': Decimal('300000'),
                'especificaciones': {'Capacidad': '120 litros', 'Motor': '1HP', 'Voltaje': '120V', 'Tambor': 'Acero'},
            },
            {
                'nombre': 'Andamio Multidireccional 2x2m',
                'descripcion': 'Sistema de andamiaje multidireccional en acero galvanizado. Incluye tablones, marcos y crucetas. Altura máxima 12m.',
                'categoria': 'Elevación y Andamios',
                'codigo_interno': 'AND-001',
                'marca': 'Layher',
                'modelo': 'Allround',
                'precio_por_dia': Decimal('45000'),
                'precio_por_semana': Decimal('270000'),
                'precio_por_mes': Decimal('900000'),
                'deposito_garantia': Decimal('200000'),
                'especificaciones': {'Material': 'Acero galvanizado', 'Modulo base': '2x2m', 'Altura máxima': '12m', 'Capacidad': '200 kg/m²'},
            },
            {
                'nombre': 'Martillo Demoledor Bosch GSH 11 E',
                'descripcion': 'Martillo demoledor eléctrico de 1500W. Para demolición de concreto, asfalto y piedra. Con sistema de vibración anti-fatiga.',
                'categoria': 'Corte y Demolición',
                'codigo_interno': 'MAR-001',
                'marca': 'Bosch',
                'modelo': 'GSH 11 E',
                'precio_por_dia': Decimal('90000'),
                'precio_por_semana': Decimal('540000'),
                'precio_por_mes': Decimal('1800000'),
                'deposito_garantia': Decimal('400000'),
                'especificaciones': {'Potencia': '1500W', 'Energía de golpe': '23J', 'Golpes': '900/min', 'Peso': '11.7 kg'},
            },
            {
                'nombre': 'Motobomba Honda WB20XD',
                'descripcion': 'Motobomba de 2" para achique y traslado de agua. Motor Honda GX160. Caudal de 600 l/min.',
                'categoria': 'Bombeo',
                'codigo_interno': 'BOM-001',
                'marca': 'Honda',
                'modelo': 'WB20XD',
                'precio_por_dia': Decimal('55000'),
                'precio_por_semana': Decimal('330000'),
                'precio_por_mes': Decimal('1100000'),
                'deposito_garantia': Decimal('250000'),
                'especificaciones': {'Motor': 'Honda GX160', 'Diámetro': '2"', 'Caudal': '600 l/min', 'Combustible': 'Gasolina'},
            },
            {
                'nombre': 'Cortadora de Piso Stihl TS 420',
                'descripcion': 'Cortadora de disco para concreto, asfalto y piedra. Disco de diamante de 12". Motor a gasolina de 3.2HP.',
                'categoria': 'Corte y Demolición',
                'codigo_interno': 'COR-001',
                'marca': 'Stihl',
                'modelo': 'TS 420',
                'precio_por_dia': Decimal('100000'),
                'precio_por_semana': Decimal('600000'),
                'precio_por_mes': Decimal('2000000'),
                'deposito_garantia': Decimal('450000'),
                'especificaciones': {'Motor': '3.2HP', 'Diámetro disco': '12" (300mm)', 'Profundidad de corte': '115mm', 'Combustible': 'Gasolina'},
            },
        ]

        for data in equipos_data:
            cat_nombre = data.pop('categoria')
            equipo, created = Equipo.objects.get_or_create(
                codigo_interno=data['codigo_interno'],
                defaults={**data, 'categoria': categorias[cat_nombre]}
            )
            if created:
                self.stdout.write(f'  Equipo: {equipo.nombre}')

        self.stdout.write(self.style.SUCCESS('\n✅ Datos de ejemplo creados exitosamente!'))
        self.stdout.write('\nAccesos de prueba:')
        self.stdout.write('  Admin: admin / admin123 → http://localhost:8000/admin/')
        self.stdout.write('  Cliente: cliente1 / cliente123')
