from ._anvil_designer import AUXTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime
from time import sleep

class AUX(AUXTemplate):
  background_task = None
  ban_task = False
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.

  def button_1_click(self, **event_args):
    """
    info_productos = {
      'numero_parte': str(self.text_area_1.text).split('\n'),
      'categoria': str(self.text_area_2.text).split('\n'),
      'tipo': str(self.text_area_3.text).split('\n'),
      'descripcion_ensel': str(self.text_area_4.text).split('\n'),
      'descripcion_cliente': str(self.text_area_5.text).split('\n'),
      'revision': str(self.text_area_6.text).split('\n')
    }
    tabla = []
    for i in range(len(info_productos['numero_parte'])):
      renglon = {
        'numero_parte': info_productos['numero_parte'][i].strip(),
        'categoria': info_productos['categoria'][i].strip(),
        'tipo': info_productos['tipo'][i].strip(),
        'descripcion_ensel': info_productos['descripcion_ensel'][i].strip(),
        'clientes': [{
          'id_cliente': 15,
          'descripcion': info_productos['descripcion_cliente'][i].strip(),
          'revision': info_productos['revision'][i].strip()
        }]
      }
      tabla.append(renglon)
    for renglon in tabla:
      for k,v in renglon.items():
        print(f"{k}: {v}")
    anvil.server.call('aux',tabla)
    """
    lista_numeros_parte = self.limpiar_lista(str(self.text_area_1.text).split('\n'))
    lista_categorias = self.limpiar_lista(str(self.text_area_2.text).split('\n'))
    lista_tipos = self.limpiar_lista(str(self.text_area_3.text).split('\n'))
    lista_descripciones_ensel = self.limpiar_lista(str(self.text_area_4.text).split('\n'))
    lista_ids_clientes = self.limpiar_lista(str(self.text_area_5.text).split('\n'))
    lista_descripcion_cliente = self.limpiar_lista(str(self.text_area_6.text).split('\n'))
    lista_revision = self.limpiar_lista(str(self.text_area_7.text).split('\n'))
    
    productos = {}
    for i in range(len(lista_numeros_parte)):
      if lista_tipos[i] == 'INTERNO':
        clientes = None
      else:
        clientes = [
          {
            'id_cliente': int(lista_ids_clientes[i]),
            'descripcion': lista_descripcion_cliente[i] if lista_descripcion_cliente[i] != None else "",
            'revision': lista_revision[i] if lista_revision[i] != None else ""
          }
        ]
      productos[lista_numeros_parte[i]] = {
          'categoria': lista_categorias[i],
          'tipo': lista_tipos[i],
          'descripcion_ensel': lista_descripciones_ensel[i] if lista_descripciones_ensel[i] != None else "",
          'clientes': clientes
          }
    """  
    for k, v in productos.items():
      print(f"{k}: {v}")
    print()
    
    
    grupos_familia = [
      self.limpiar_lista(str(self.text_area_8.text).split('\n')), #nietos
      self.limpiar_lista(str(self.text_area_9.text).split('\n')), #hijos
      self.limpiar_lista(str(self.text_area_10.text).split('\n')) #facturables
    ]
    """
    task = anvil.server.call('launch_background_task',productos,datetime.now())
    while task.is_running():
      self.label_progreso.text = task.get_state()['progreso']
    print(task.get_termination_status())
    
  def limpiar_lista(self, lista):
    for item in lista:
      while "  " in item:
        item.replace("  "," ")
      item.strip()
    return lista

  def button_2_click(self, **event_args):
    task = anvil.server.call('launch_background_task',datetime.now())
    sleep(5)
    while task.is_running():
      self.label_progreso.text = task.get_state()['progreso']
    print(task.get_termination_status())

  def button_subir_hijos_click(self, **event_args):
    dicc = {
      '264': [44, 97],
      '381': [365, 375],
      '511': [296, 123],
      '413': [386, 234],
      '435': [528, 498],
      '3': [1, 2],
      '6': [4, 5],
      '9': [7, 8],
      '12': [10, 11],
      '15': [13, 14],
      '392': [163, 127],
      '419': [520, 505],
      '421': [417, 425],
      '427': [538, 482],
      '471': [537, 449],
      '472': [278, 329],
      '70': [238, 190, 169],
      '479': [529, 434],
      '552': [516, 541],
      '481': [408, 470],
      '535': [493, 59],
      '499': [439, 459],
      '534': [457, 465],
      '485': [450, 53],
      '490': [405, 491],
      '402': [125, 100, 229],
      '131': [177, 91],
      '195': [152, 184],
      '277': [366, 93, 74],
      '337': [153, 244],
      '328': [385, 389],
      '387': [223, 76],
      '124': [348, 292],
      '128': [284, 283, 297],
      '372': [203, 360, 43],
      '349': [161, 210, 346],
      '311': [196, 316],
      '268': [291, 347],
      '343': [75, 130, 194],
      '240': [335, 182],
      '187': [64, 137],
      '146': [89, 214],
      '134': [258, 108, 315],
      '321': [252, 248],
      '227': [48, 211, 107],
      '330': [322, 121, 286],
      '173': [80, 185],
      '154': [51, 164],
      '251': [140, 103],
      '118': [179, 186, 178],
      '126': [245, 175],
      '116': [188, 282, 142],
      '122': [37, 46],
      '303': [54, 341, 344],
      '111': [333, 298],
      '233': [334,202],
      '147': [293, 55],
      '331': [304, 309],
      '212': [94, 181],
      '260': [357, 361],
      '92': [83, 269],
      '235': [201, 176],
      '215': [193, 98],
      '237': [133, 354],
      '113': [371, 290],
      '139': [342, 209, 305],
      '216': [82, 246],
      '105': [270, 221],
      '363': [138, 143],
      '149': [67, 362],
      '289': [364, 224],
      '160': [69, 197],
      '295': [230, 166, 326],
      '226': [340, 279],
      '307': [312, 145],
      '388': [115, 61, 136]
    }
    self.background_task = anvil.server.call('aux', dicc)
    self.ban_task = True

  def timer_1_tick(self, **event_args):
    if self.ban_task:
      self.label_1_copy.text = self.background_task.get_state()['progreso']
