from ._anvil_designer import BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROSTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime
from time import sleep
from ..BIBLIOTECAVIRTUAL_PRODUCCION_VISORARCHIVOS import BIBLIOTECAVIRTUAL_PRODUCCION_VISORARCHIVOS


class BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS(BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROSTemplate):
  datos = {}
  biblioteca = []
  
  def __init__(self, datos, **properties):
    self.init_components(**properties)
    self.datos = datos
    self.set_event_handler('x-subir_archivo', self.subir_archivo)
    self.set_event_handler('x-visualizar_archivo', self.visualizar_archivo)
    self.button_actualizar_click()

  def subir_archivo(self, datos, **event_args):
    self.datos.update(**datos)
    self.datos['marca_temporal'] = datetime.now()
    anvil.server.call('subir_archivo_a_biblioteca', self.datos)
    self.button_actualizar_click()

  def visualizar_archivo(self, datos, **event_args):
    self.datos.update(**datos)
    alert(
      BIBLIOTECAVIRTUAL_PRODUCCION_VISORARCHIVOS(self.datos),
      title = "VISOR DE DOCUMENTOS",
      buttons = [],
      large = True
    )
  def button_actualizar_click(self, **event_args):
    self.repeating_panel_biblioteca.items = []
    self.datos['marca_temporal'] = datetime.now()
    task_obtener_biblioteca_virtual = anvil.server.call('lanzar_background_task_obtener_biblioteca_virtual',self.datos)
    sleep(2)
    with Notification(task_obtener_biblioteca_virtual.get_state()['progreso']):
      while task_obtener_biblioteca_virtual.is_running():
        pass
    if task_obtener_biblioteca_virtual.get_termination_status() == 'completed':
      self.biblioteca = list(task_obtener_biblioteca_virtual.get_state()['items'])
      self.biblioteca.sort(key=lambda d:d['numero_parte'])
      self.text_box_filtro_numero_parte_change()
    else:
      alert("Ocurrió un problema al intentar cargar la base de datos con los registros de la biblioteca virtual:\nERROR WHEN TRYING TO LAUNCH BACKGROUND TASK\n\nNotifica este error al equipo de Sistemas.")

  def text_box_filtro_numero_parte_change(self, **event_args):
    """
    items = self.biblioteca.copy()
    if len(self.text_box_filtro_numero_parte.text) > 0:
      items = [item for item in items if str(self.text_box_filtro_numero_parte.text).upper() in str(item['numero_parte']).upper()]
    self.repeating_panel_biblioteca.items = items
    """
    self.filtros()
  
  def text_box_filtro_descripcion_change(self, **event_args):
    self.filtros()

  def filtros(self):
    items = self.biblioteca.copy()
    if len(self.text_box_filtro_numero_parte.text) > 0:
      items = [item for item in items if str(self.text_box_filtro_numero_parte.text).upper() in str(item['numero_parte']).upper()]
    if len(self.text_box_filtro_descripcion.text) > 0:
      items = [item for item in items if str(self.text_box_filtro_descripcion.text).upper() in str(item['descripcion']).upper()]
    self.repeating_panel_biblioteca.items = items

  


