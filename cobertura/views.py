

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
from shapely.geometry import Point, shape
from .models import Store, CoverageZone
from .serializers import StoreSerializer

class CoberturaView(APIView):
	def post(self, request):
		ciudad = request.data.get('ciudad')
		direccion = request.data.get('direccion')
		if not ciudad or not direccion:
			return Response({'error': 'Debe proporcionar ciudad y dirección.'}, status=status.HTTP_400_BAD_REQUEST)


		# Geocodificar dirección con manejo de errores
		geolocator = Nominatim(user_agent="geoapi")
		try:
			location = geolocator.geocode(f"{direccion}, {ciudad}")
		except Exception as e:
			return Response({'error': f'No se pudo geocodificar la dirección (timeout o error de red): {str(e)}'}, status=status.HTTP_400_BAD_REQUEST)
		if not location:
			return Response({'error': 'No se pudo geocodificar la dirección.'}, status=status.HTTP_400_BAD_REQUEST)
		user_point = (location.latitude, location.longitude)

		# Buscar tienda más cercana

		stores = Store.objects.all()
		if not stores:
			store_serializer = None
		else:
			closest_store = min(stores, key=lambda store: geodesic(user_point, (store.latitude, store.longitude)).km)
			store_serializer = StoreSerializer(closest_store)


		# Verificar cobertura real usando shapely
		cobertura = False
		user_shapely_point = Point(user_point[1], user_point[0])  # shapely usa (lon, lat)
		for zone in CoverageZone.objects.all():
			try:
				polygon = shape(zone.geojson)
				if polygon.contains(user_shapely_point):
					cobertura = True
					break
			except Exception:
				continue

		return Response({
			'cobertura': cobertura,
			'tienda_mas_cercana': store_serializer.data if store_serializer else None
		})
