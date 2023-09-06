import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

dicc_aux_tipos_documentos = {
    "amef": "AMEF",
    "empaque": "INSTRUCCIÓN DE EMPAQUE",
    "instruccion_interna": "INSTRUCCIÓN INTERNA",
    "plan_control": "PLAN DE CONTROL",
    "diagrama_flujo": "DIAGRAMA DE FLUJO"
  }

@anvil.server.callable
def aux(tabla):
  for item in tabla:
    app_tables.numerosparte_registro_infobase.add_row(
      id_renglon=max([renglon['id_renglon'] for renglon in app_tables.numerosparte_registro_infobase.search()]) + 1 if len(app_tables.numerosparte_registro_infobase.search()) > 0 else 1,
      id_registro_numero_parte=max([renglon['id_registro_numero_parte'] for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal=True)]) + 1 if len(app_tables.numerosparte_registro_infobase.search()) > 0 else 1,
      registro_principal=True,
      registro_activo=True,
      numero_parte = item['numero_parte'],
      tipo=item['tipo'],
      categoria=item['categoria'],
      descripcion_ensel=item['descripcion_ensel'],
      clientes=item['clientes']
    )
  
@anvil.server.callable
def obtener_biblioteca_virtual(datos):
  """datos['id_usuario_erp'] = 0 #Operación atribuíble a ERP aunque es accionada por un usuario.
  ids_numeros_parte_ensel = [renglon['id_registro_numero_parte'] for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal=True)]
  ids_numeros_parte_biblioteca = [renglon['id_numero_parte'] for renglon in app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)]
  for id_numero_parte in ids_numeros_parte_ensel:
    if id_numero_parte not in ids_numeros_parte_biblioteca:
      nuevo_renglon = app_tables.produccion_bibliotecavirtual_registros.add_row(
        id_renglon = max([renglon['id_renglon'] for renglon in app_tables.produccion_bibliotecavirtual_registros.search()]) + 1 if len(app_tables.produccion_bibliotecavirtual_registros.search()) > 0 else 1,
        id_registro_entrada = max([renglon['id_registro_entrada'] for renglon in app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)]) + 1 if len(app_tables.produccion_bibliotecavirtual_registros.search()) > 0 else 1,
        id_numero_parte= id_numero_parte,
        registro_principal=True,
        operacion='Incorporación automática de número de parte.',
        id_usuario_registrador=datos['id_usuario_erp'],
        marca_temporal=datos['marca_temporal']
      )
  """
  dicc_numeros_parte = {}
  dicc_biblioteca = app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)
  ids_usuarios_empaque = app_tables.produccion_bibliotecavirtual_equipotrabajo.get()['empaque']
  print("id_usuario_erp: ",datos['id_usuario_erp'],"\nids_usuarios_empaque: ",ids_usuarios_empaque)
  if datos['id_usuario_erp'] in ids_usuarios_empaque:
    dicc_clientes = {str(renglon['id_registro_cliente']): renglon['nombre_cliente'] for renglon in app_tables.clientes_registro_infobase.search(registro_principal=True)}
    for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal = True):
      descripcion = ""
      for item in renglon['clientes']:
        descripcion += f"{dicc_clientes[str(item['id_cliente'])]}: "
        descripcion += f"{item['descripcion']} " if item['descripcion'] not in ["",None] else ""
        #descripcion += f"Rev. {item['revision']}\n" if item['revision'] not in ["",None] else ""
        descripcion += '\n'
        dicc_numeros_parte.update({str(renglon['id_registro_numero_parte']): {'numero_parte': renglon['numero_parte'], 'descripcion': descripcion}})
  else:
    dicc_numeros_parte = {str(renglon['id_registro_numero_parte']): {'numero_parte': renglon['numero_parte'], 'descripcion': renglon['descripcion_ensel']} for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal = True)}
  items = []
  for item in dicc_biblioteca:
    dicc_item = dict(item)
    dicc_item['numero_parte'] = dicc_numeros_parte[str(dicc_item['id_numero_parte'])]['numero_parte']
    dicc_item['descripcion'] = dicc_numeros_parte[str(dicc_item['id_numero_parte'])]['descripcion']
    items.append(dicc_item)
  return items

@anvil.server.callable
def obtener_biblioteca_virtual_2(datos):
  dicc_numeros_parte = {}
  dicc_biblioteca = app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)
  ids_usuarios_empaque = app_tables.produccion_bibliotecavirtual_equipotrabajo.get()['empaque']
  if datos['id_usuario_erp'] in ids_usuarios_empaque:
    dicc_clientes = {str(renglon['id_registro_cliente']): renglon['nombre_cliente'] for renglon in app_tables.clientes_registro_infobase.search(registro_principal=True)}
    for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal = True):
      descripcion = ""
      for item in renglon['clientes']:
        descripcion += f"{dicc_clientes[str(item['id_cliente'])]}: "
        descripcion += f"{item['descripcion']} " if item['descripcion'] not in ["",None] else ""
        #descripcion += f"Rev. {item['revision']}\n" if item['revision'] not in ["",None] else ""
        descripcion += '\n'
        dicc_numeros_parte.update({str(renglon['id_registro_numero_parte']): {'numero_parte': renglon['numero_parte'], 'descripcion': descripcion}})
  else:
    dicc_numeros_parte = {str(renglon['id_registro_numero_parte']): {'numero_parte': renglon['numero_parte'], 'descripcion': renglon['descripcion_ensel']} for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal = True)}
  items = []
  for item in dicc_biblioteca:
    dicc_item = dict(item)
    dicc_item['numero_parte'] = dicc_numeros_parte[str(dicc_item['id_numero_parte'])]['numero_parte']
    dicc_item['descripcion'] = dicc_numeros_parte[str(dicc_item['id_numero_parte'])]['descripcion']
    items.append(dicc_item)
  return items

@anvil.server.callable
def subir_archivo_a_biblioteca(datos):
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
  
  if nuevo_renglon[datos['clave']] == None:
    nuevo_renglon['operacion'] = f"Carga de {dicc_aux_tipos_documentos[datos['clave']]}."
  else:
    nuevo_renglon['operacion'] = f"Actualización de {dicc_aux_tipos_documentos[datos['clave']]}."
    
@anvil.server.callable
def obtener_id_numero_parte(numero_parte):
  return app_tables.numerosparte_registro_infobase.get(numero_parte=numero_parte, registro_principal=True)['id_registro_numero_parte']

@anvil.server.callable
def obtener_documento_biblioteca_virtual(datos):
  id_numero_parte = obtener_id_numero_parte(datos['numero_parte'])
  print(id_numero_parte)
  print(datos['clave'])
  return app_tables.produccion_bibliotecavirtual_registros.get(registro_principal=True, id_numero_parte=id_numero_parte)[datos['clave']]

@anvil.server.callable
def responsables_documentos():
  return dict(app_tables.produccion_bibliotecavirtual_equipotrabajo.get(registro_principal=True))