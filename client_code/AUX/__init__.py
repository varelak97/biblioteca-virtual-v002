from ._anvil_designer import AUXTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime
from time import sleep

class AUX(AUXTemplate):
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