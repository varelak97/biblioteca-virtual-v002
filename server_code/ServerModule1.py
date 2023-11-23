import anvil.google.auth, anvil.google.drive, anvil.google.mail
from anvil.google.drive import app_files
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
def heartbeat(ping):
  return "pong"

@anvil.server.background_task
def hijos(dicc):
  anvil.server.task_state['progreso'] = "COMENZANDO"
  i = 0
  for k, v in dicc.items():
    i += 1
    anvil.server.task_state['progreso'] = f"{i} / {len(dicc.keys())}"
    app_tables.numerosparte_registro_infobase.get(id_registro_numero_parte=int(k), registro_principal=True).update(id_hijos=v)
  anvil.server.task_state['progreso'] = "TERMINADO"
  
@anvil.server.callable
def aux(dicc):
  return anvil.server.launch_background_task('hijos', dicc)

@anvil.server.background_task
def importar_facturables(marca_temporal):
  anvil.server.task_state['progreso'] = None
  ids_numeros_parte_ensel = [renglon['id_registro_numero_parte'] for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal=True, tipo="FACTURABLE")]
  ids_numeros_parte_biblioteca = [renglon['id_numero_parte'] for renglon in app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)]
  dif = len(ids_numeros_parte_ensel) - len(ids_numeros_parte_biblioteca)
  i = 0
  for id_numero_parte in ids_numeros_parte_ensel:
    i += 1
    anvil.server.task_state['progreso'] = f"{i} / {dif}"
    if id_numero_parte not in ids_numeros_parte_biblioteca:
      nuevo_renglon = app_tables.produccion_bibliotecavirtual_registros.add_row(
        id_renglon = max([renglon['id_renglon'] for renglon in app_tables.produccion_bibliotecavirtual_registros.search()]) + 1 if len(app_tables.produccion_bibliotecavirtual_registros.search()) > 0 else 1,
        id_registro_entrada = max([renglon['id_registro_entrada'] for renglon in app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)]) + 1 if len(app_tables.produccion_bibliotecavirtual_registros.search()) > 0 else 1,
        id_numero_parte= id_numero_parte,
        registro_principal=True,
        operacion='Incorporación automática de número de parte.',
        id_usuario_registrador=0,
        marca_temporal=marca_temporal
      )
  anvil.server.task_state['progreso'] = "¡TERMINÉ!"
  

@anvil.server.callable
def launch_background_task(marca_temporal):
  return anvil.server.launch_background_task('importar_facturables', marca_temporal)

@anvil.server.background_task
def carga_masiva(productos, marca_temporal):
  anvil.server.task_state['progreso'] = None
  numeros_parte_existentes = [r['numero_parte'] for r in app_tables.numerosparte_registro_infobase.search(registro_principal = True)]
  i = 0
  for numero_parte, columnas in productos.items():
    i += 1
    anvil.server.task_state['progreso'] = f"{i} / {len(productos)}"
    if numero_parte not in numeros_parte_existentes:
      app_tables.numerosparte_registro_infobase.add_row(
        id_renglon=max([renglon['id_renglon'] for renglon in app_tables.numerosparte_registro_infobase.search()]) + 1 if len(app_tables.numerosparte_registro_infobase.search()) > 0 else 1,
        id_registro_numero_parte=max([renglon['id_registro_numero_parte'] for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal=True)]) + 1 if len(app_tables.numerosparte_registro_infobase.search()) > 0 else 1,
        registro_principal=True,
        registro_activo=True,
        numero_parte = numero_parte,
        tipo=columnas['tipo'],
        categoria=columnas['categoria'],
        descripcion_ensel=columnas['descripcion_ensel'],
        revision_ensel='',
        clientes=columnas['clientes'],
        comentarios_renglon='Carga masiva (Sistemas)',
        operacion="Alta",
        id_usuario_registrador=1,
        marca_temporal=marca_temporal
      )
  anvil.server.task_state['progreso'] = "¡TERMINÉ!"
    
"""    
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
"""  
@anvil.server.callable
def lanzar_background_task_obtener_biblioteca_virtual(datos):
  return anvil.server.launch_background_task('obtener_biblioteca_virtual', datos)
  
@anvil.server.background_task
def obtener_biblioteca_virtual(datos):
  """datos['id_usuario_erp'] = 0 #Operación atribuíble a ERP aunque es accionada por un usuario.
  ids_numeros_parte_ensel = [renglon['id_registro_numero_parte'] for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal=True, tipo="FACTURABLE")]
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
  
  dicc_numeros_parte = {}
  dicc_biblioteca = app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)
  ids_usuarios_empaque = app_tables.produccion_bibliotecavirtual_equipotrabajo.get()['empaque']
  if datos['id_usuario_erp'] in ids_usuarios_empaque:
  dicc_clientes = {str(renglon['id_registro_cliente']): renglon['nombre_cliente'] for renglon in app_tables.clientes_registro_infobase.search(registro_principal=True)}
    for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal = True, tipo="FACTURABLE"):
      descripcion = ""
      for item in renglon['clientes']:
        descripcion += f"[{dicc_clientes[str(item['id_cliente'])]}]: "
        descripcion += f"{item['descripcion']} " if item['descripcion'] not in ["",None] else ""
        #descripcion += f"Rev. {item['revision']}\n" if item['revision'] not in ["",None] else ""
        descripcion += '\n'
        dicc_numeros_parte.update({str(renglon['id_registro_numero_parte']): {'numero_parte': renglon['numero_parte'], 'descripcion': descripcion}})
  else:
  """
  anvil.server.task_state['progreso'] = "Cargando..."
  dicc_numeros_parte = {str(renglon['id_registro_numero_parte']): {'numero_parte': renglon['numero_parte'], 'descripcion': renglon['descripcion_ensel']} for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal = True)}
  dicc_biblioteca = app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)
  items = []
  for item in dicc_biblioteca:
    #if item['id_numero_parte'] in [3,6,9,12,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,406]:
      #dicc_item = dict(item)
      dicc_item = {}
      dicc_item['id_registro_entrada'] = item['id_registro_entrada']
      dicc_item['numero_parte'] = dicc_numeros_parte[str(item['id_numero_parte'])]['numero_parte']
      dicc_item['descripcion'] = dicc_numeros_parte[str(item['id_numero_parte'])]['descripcion']
      for k in ['amef','empaque','instruccion_interna','plan_control','diagrama_flujo']:
        dicc_item[k] = False if item[k] == None else True
      items.append(dicc_item)
  anvil.server.task_state['progreso'] = "Terminado"
  anvil.server.task_state['items'] = items
  #return items

@anvil.server.callable
def lanzar_background_task_obtener_biblioteca_virtual_2(datos):
  return anvil.server.launch_background_task('obtener_biblioteca_virtual_2', datos)
  
@anvil.server.background_task
def obtener_biblioteca_virtual_2(datos):
  anvil.server.task_state['progreso'] = "Cargando..."
  dicc_numeros_parte = {}
  dicc_biblioteca = app_tables.produccion_bibliotecavirtual_registros.search(registro_principal=True)
  dicc_numeros_parte = {str(renglon['id_registro_numero_parte']): {'numero_parte': renglon['numero_parte'], 'descripcion': renglon['descripcion_ensel']} for renglon in app_tables.numerosparte_registro_infobase.search(registro_principal = True)}
  items = []
  
  for item in dicc_biblioteca:
    if item['id_numero_parte'] in [3,6,9,12,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,406]:
      dicc_item = {}
      dicc_item['numero_parte'] = dicc_numeros_parte[str(item['id_numero_parte'])]['numero_parte']
      dicc_item['descripcion'] = dicc_numeros_parte[str(item['id_numero_parte'])]['descripcion']
      items.append(dicc_item)
  anvil.server.task_state['progreso'] = "Terminado"
  anvil.server.task_state['items'] = items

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
  try:
    anvil.google.mail.send(
      to = ["qc@ensel.org"],
      subject = f"[ERP] Biblioteca Virtual: Nuevo documento {dicc_aux_tipos_documentos[datos['clave']]} para número de parte {datos['numero_parte']}.",
      html = f"Hola, Jefe de Calidad.<p>Se ha subido un nuevo documento <b>{dicc_aux_tipos_documentos[datos['clave']]}</b> para el número de parte <b>{datos['numero_parte']}</b>.<p>Accede al portal para poder revisarlo.<p><p>Sistema ERP de Ensel Technologies."
    )
  except:
    pass
    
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

@anvil.server.callable
def registro_documentos_numero_parte(numero_parte):
  id_numero_parte = obtener_id_numero_parte(numero_parte)
  return app_tables.produccion_bibliotecavirtual_registros.get(id_numero_parte=id_numero_parte, registro_principal=True)

@anvil.server.callable
def obtener_historial(id_registro_entrada):
  dicc_empleados = {str(r['id_registro_empleado']): r['nombre_completo'] for r in app_tables.rh_empleados_infobase.search(registro_principal=True)}
  dicc_usuarios_erp = {str(r['id_registro_usuario']): dicc_empleados[str(r['id_registro_empleado'])] for r in app_tables.sistemas_usuarios_erp_registro.search(registro_principal=True)}
  
  dicc_claves = {
    'amef': 'AMEF',
    'empaque': 'INSTRUCCIÓN DE EMPAQUE',
    'instruccion_interna': 'INSTRUCCIÓN INTERNA',
    'plan_control': 'PLAN DE CONTROL',
    'diagrama_flujo': 'DIAGRAMA DE FLUJO'
  }
  datos = {'ALTA': ""}
  datos.update(**{k: [] for k in dicc_claves.keys()})
  
  for r in app_tables.produccion_bibliotecavirtual_registros.search(id_registro_entrada=id_registro_entrada):
    print(dict(r))
    if "Incorporación" in r['operacion']:
      datos['ALTA'] = str(r['marca_temporal'])[0:19]
    elif 'AMEF' in r['operacion']:
      datos['amef'].append(
        {
          'id_item': len(datos['amef']),
          'marca_temporal': str(r['marca_temporal'])[0:19],
          'usuario_erp': dicc_usuarios_erp[str(r['id_usuario_registrador'])],
          'nombre_documento': r['amef'].name,
          'archivo': r['amef'],
          'clave': 'amef'
        }
      )
    elif 'INSTRUCCIÓN DE EMPAQUE' in r['operacion']:
      datos['empaque'].append(
        {
          'id_item': len(datos['empaque']),
          'marca_temporal': str(r['marca_temporal'])[0:19],
          'usuario_erp': dicc_usuarios_erp[str(r['id_usuario_registrador'])],
          'nombre_documento': r['empaque'].name,
          'archivo': r['empaque'],
          'clave': 'empaque'
        }
      )
    elif 'INSTRUCCIÓN INTERNA' in r['operacion']:
      datos['instruccion_interna'].append(
        {
          'id_item': len(datos['instruccion_interna']),
          'marca_temporal': str(r['marca_temporal'])[0:19],
          'usuario_erp': dicc_usuarios_erp[str(r['id_usuario_registrador'])],
          'nombre_documento': r['instruccion_interna'].name,
          'archivo': r['instruccion_interna'],
          'clave': 'instruccion_interna'
        }
      )
    elif 'PLAN DE CONTROL' in r['operacion']:
      datos['plan_control'].append(
        {
          'id_item': len(datos['plan_control']),
          'marca_temporal': str(r['marca_temporal'])[0:19],
          'usuario_erp': dicc_usuarios_erp[str(r['id_usuario_registrador'])],
          'nombre_documento': r['plan_control'].name,
          'archivo': r['plan_control'],
          'clave': 'plan_control'
        }
      )
    elif 'DIAGRAMA DE FLUJO' in r['operacion']:
      datos['diagrama_flujo'].append(
        {
          'id_item': len(datos['diagrama_flujo']),
          'marca_temporal': str(r['marca_temporal'])[0:19],
          'usuario_erp': dicc_usuarios_erp[str(r['id_usuario_registrador'])],
          'nombre_documento': r['diagrama_flujo'].name,
          'archivo': r['diagrama_flujo'],
          'clave': 'diagrama_flujo'
        }
      )
  return datos