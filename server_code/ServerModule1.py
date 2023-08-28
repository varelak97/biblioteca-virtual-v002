import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

@anvil.server.callable
def obtener_biblioteca_virtual():
  dicc_numeros_parte = {str(renglon['id_registro_numero_parte']): renglon['numero_parte'] for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal = True)}
  dicc_biblioteca = app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)
  items = []
  for item in dicc_biblioteca:
    dicc_item = dict(item)
    dicc_item['numero_parte'] = dicc_numeros_parte[str(dicc_item['id_numero_parte'])]
    items.append(dicc_item)
  return items

@anvil.server.callable
def subir_archivo_a_biblioteca(datos):
  print(datos)
  id_numero_parte = obtener_id_numero_parte(datos['numero_parte'])
  renglon_anterior = app_tables.produccion_bibliotecavirtual_registros.get(registro_principal=True, id_numero_parte=id_numero_parte)
  if renglon_anterior != None:
    nuevo_renglon = app_tables.produccion_bibliotecavirtual_registros.add_row(**dict(renglon_anterior))
    renglon_anterior['registro_principal'] = False
    
  else:
    nuevo_renglon = app_tables.produccion_bibliotecavirtual_registros.add_row()
    nuevo_renglon['id_registro_entrada'] = max([r['id_registro_entrada'] for r in app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)]) + 1 if len(app_tables.produccion_bibliotecavirtual_registros.search()) > 0 else 1
    nuevo_renglon['registro_principal'] = True
    nuevo_renglon['id_numero_parte'] = id_numero_parte

  nuevo_renglon['id_renglon'] = max([r['id_renglon'] for r in app_tables.produccion_bibliotecavirtual_registros.search()]) + 1 if len(app_tables.produccion_bibliotecavirtual_registros.search()) > 0 else 1
  nuevo_renglon[datos['clave']] = datos['archivo']
  nuevo_renglon['id_usuario_registrador'] = datos['id_usuario_erp']
  nuevo_renglon['marca_temporal'] = datos['marca_temporal']
  
  dicc_aux = {
    "amef": "AMEF",
    "empaque": "INSTRUCCIÓN DE EMPAQUE",
    "instruccion_interna": "INSTRUCCIÓN INTERNA",
    "plan_control": "PLAN DE CONTROL",
    "diagrama_flujo": "DIAGRAMA DE FLUJO"
  }
  if nuevo_renglon[datos['clave']] == None:
    nuevo_renglon['operacion'] = f"Carga de {dicc_aux[datos['clave']]}."
  else:
    nuevo_renglon['operacion'] = f"Actualización de {dicc_aux[datos['clave']]}."
    
@anvil.server.callable
def obtener_id_numero_parte(numero_parte):
  return app_tables.numerosparte_registro_infobase.get(numero_parte=numero_parte, registro_principal=True)['id_registro_numero_parte']