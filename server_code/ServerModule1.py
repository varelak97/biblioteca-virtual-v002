import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

@anvil.server.callable
def obtener_biblioteca_virtual():
  return app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)

@anvil.server.callable
def subir_archivo_a_biblioteca(numero_parte, clave, archivo):
  id_numero_parte = anvil.server.call('obtener_id_numero_parte', numero_parte)
  #renglon_anterior = app_tables.produccion_bibliotecavirtual_registros.get(registro_principal=True, numero_parte)