import json
from django.core.management.base import BaseCommand
from cobertura.models import Store, CoverageZone
from pathlib import Path

class Command(BaseCommand):
    help = 'Importa tiendas y zonas de cobertura desde los archivos JSON.'

    def handle(self, *args, **kwargs):
        base_dir = Path(__file__).resolve().parent.parent.parent.parent

        # Importar tiendas
        stores_path = base_dir / 'euro_callcenter_data.json'
        with open(stores_path, encoding='utf-8') as f:
            data = json.load(f)
            stores = data.get('euro_stores', [])
            Store.objects.all().delete()
            for s in stores:
                Store.objects.create(
                    name=s.get('NombreOficial'),
                    address=s.get('Direccion'),
                    city=s.get('Municipio'),
                    latitude=s.get('lat'),
                    longitude=s.get('lon')
                )
        self.stdout.write(self.style.SUCCESS(f"Importadas {len(stores)} tiendas."))

        # Importar zonas de cobertura
        zones_path = base_dir / 'coberturas_euro_geojson.json'
        with open(zones_path, encoding='utf-8') as f:
            geojson = json.load(f)
            CoverageZone.objects.all().delete()
            for feature in geojson.get('features', []):
                CoverageZone.objects.create(
                    name=feature['properties'].get('name', 'zona'),
                    geojson=feature['geometry']
                )
        self.stdout.write(self.style.SUCCESS(f"Importadas {len(geojson.get('features', []))} zonas de cobertura."))
