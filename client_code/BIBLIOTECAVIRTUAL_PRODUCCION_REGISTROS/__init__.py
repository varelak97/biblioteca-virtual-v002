from ._anvil_designer import BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROSTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime
from time import sleep
from ..BIBLIOTECAVIRTUAL_PRODUCCION_VISORARCHIVOS import BIBLIOTECAVIRTUAL_PRODUCCION_VISORARCHIVOS
from ..BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL import BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL
from ..BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISOR import BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISOR

class BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS(BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROSTemplate):
  datos = {}
  biblioteca = []
  claves = []
  drop_downs = []

  def __init__(self, datos, **properties):
    self.init_components(**properties)
    self.repeating_panel_biblioteca.items = []
    self.datos = datos
    self.set_event_handler('x-subir_archivo', self.subir_archivo)
    self.set_event_handler('x-visualizar_archivo', self.visualizar_archivo)
    self.set_event_handler('x-visualizar_historial', self.visualizar_historial)
    
    self.claves = ["amef", "empaque", "instruccion_interna", "plan_control", "diagrama_flujo"]
    self.drop_downs = [self.drop_down_filtro_amef, self.drop_down_filtro_empaque, self.drop_down_filtro_instruccion_interna, self.drop_down_filtro_plan_control, self.drop_down_filtro_diagrama_flujo]
    #self.button_actualizar_click() #################### DESACTIVA CARGAR DE BIBLIOTECA

  def subir_archivo(self, datos, **event_args):
    self.datos.update(**datos)
    self.datos['marca_temporal'] = datetime.now()
    anvil.server.call('subir_archivo_a_biblioteca', self.datos)
    self.button_actualizar_click()

  def visualizar_archivo(self, datos, **event_args):
    self.datos.update(**datos)
    ban_archivo_actualizado = alert(
      BIBLIOTECAVIRTUAL_PRODUCCION_VISORARCHIVOS(self.datos),
      title = "VISOR DE DOCUMENTOS",
      buttons = [],
      large = True
    )
    if ban_archivo_actualizado:
      self.datos['recargar_registros'] = True
      self.visualizar_archivo(self.datos)
    elif self.datos['recargar_registros']:
      self.button_actualizar_click()
      #self.datos['recargar_registros'] = False
  
  def visualizar_historial(self, datos, **event_args):
    self.datos.update(**datos)
    alert(
      BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL(self.datos),
      title = f"HISTORIAL DE CARGA DE DOCUMENTOS:\n{datos['numero_parte']} {datos['descripcion']}",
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
      self.filtros()
    else:
      alert("Ocurrió un problema al intentar cargar la base de datos con los registros de la biblioteca virtual:\nERROR WHEN TRYING TO LAUNCH BACKGROUND TASK\n\nNotifica este error al equipo de Sistemas.")

  def filtros(self):
    items = self.biblioteca.copy()
    if len(self.text_box_filtro_numero_parte.text) > 0:
      items = [item for item in items if str(self.text_box_filtro_numero_parte.text).upper() in str(item['numero_parte']).upper()]
    if len(self.text_box_filtro_descripcion.text) > 0:
      items = [item for item in items if str(self.text_box_filtro_descripcion.text).upper() in str(item['descripcion']).upper()]

    for i in range(len(self.claves)):
      ban_aux = True if self.drop_downs[i].selected_value == "SUBIDO" else False if self.drop_downs[i].selected_value == "PENDIENTE" else None
      if ban_aux != None:
        items = [item for item in items if bool(item[self.claves[i]])==ban_aux]
    self.repeating_panel_biblioteca.items = items

  def text_box_filtro_numero_parte_change(self, **event_args):
    self.filtros()

  def text_box_filtro_descripcion_change(self, **event_args):
    self.filtros()

  def drop_down_filtro_amef_change(self, **event_args):
    self.filtros()

  def drop_down_filtro_empaque_change(self, **event_args):
    self.filtros()

  def drop_down_filtro_instruccion_interna_change(self, **event_args):
    self.filtros()

  def drop_down_filtro_plan_control_change(self, **event_args):
    self.filtros()

  def drop_down_filtro_diagrama_flujo_change(self, **event_args):
    self.filtros()

  def timer_latido_tick(self, **event_args):
    pong = anvil.server.call_s('heartbeat', "ping")
