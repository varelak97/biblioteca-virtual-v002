from ._anvil_designer import PRODUCCION_BIBLIOTECAVIRTUAL_REGISTROSTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime


class PRODUCCION_BIBLIOTECAVIRTUAL_REGISTROS(PRODUCCION_BIBLIOTECAVIRTUAL_REGISTROSTemplate):
  datos = {}
  biblioteca = []
  
  def __init__(self, datos, **properties):
    self.init_components(**properties)
    self.datos = datos

    self.set_event_handler('x-subir_archivo', self.subir_archivo)
    
    self.button_actualizar_click()

  def subir_archivo(self, datos, **event_args):
    print("'raise_event en padre ejecutado'")
    self.datos.update(**datos)
    self.datos['marca_temporal'] = datetime.now()
    anvil.server.call('subir_archivo_a_biblioteca', self.datos)
    self.button_actualizar_click()
  
  def button_actualizar_click(self, **event_args):
    self.biblioteca = list(anvil.server.call('obtener_biblioteca_virtual'))
    self.biblioteca.sort(key=lambda d:d['numero_parte'])
    self.text_box_filtro_numero_parte_change()

  def text_box_filtro_numero_parte_change(self, **event_args):
    items = self.biblioteca.copy()
    if len(self.text_box_filtro_numero_parte.text) > 0:
      items = [item for item in items if str(self.text_box_filtro_numero_parte.text).upper() in str(item['numero_parte']).upper()]
    self.repeating_panel_biblioteca.items = items

  


