from opensky_api import OpenSkyApi

# O bbox deve ser: [min_latitude, max_latitude, min_longitude, max_longitude]
# Exemplo aproximado para o Brasil
brazil_bbox = (-35.0, 5.0, -75.0, -30.0)

api = OpenSkyApi()
states = api.get_states(bbox=brazil_bbox)

if states:
    for s in states.states: #se retornar nulo o programa não le
        if s.baro_altitude and s.longitude:
             print(f"Voo {s.callsign} - País: {s.     origin_country} - Altitude: {s.baro_altitude} - Longitude: {s.longitude} ")