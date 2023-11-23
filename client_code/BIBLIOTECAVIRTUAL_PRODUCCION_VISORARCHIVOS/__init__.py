from ._anvil_designer import BIBLIOTECAVIRTUAL_PRODUCCION_VISORARCHIVOSTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil.js.window import jQuery
from anvil.js import get_dom_node
from functools import partial
from datetime import datetime
import anvil.js.window

class BIBLIOTECAVIRTUAL_PRODUCCION_VISORARCHIVOS(BIBLIOTECAVIRTUAL_PRODUCCION_VISORARCHIVOSTemplate):
  
  datos = {}
  dicc_aux_tipos_documentos = {}
  iframe = None
  dom_node = None

  def __init__(self, datos, **properties):
    self.init_components(**properties)
    self.datos = datos
    self.dom_node = get_dom_node(self.column_panel_visor_documento)
    self.dicc_aux_tipos_documentos = {
      "amef": "AMEF",
      "empaque": "INSTRUCCIÓN DE EMPAQUE",
      "instruccion_interna": "INSTRUCCIÓN INTERNA",
      "plan_control": "PLAN DE CONTROL",
      "diagrama_flujo": "DIAGRAMA DE FLUJO"
    }
    self.label_tipo_documento.text = self.dicc_aux_tipos_documentos[self.datos['clave']]
    self.label_numero_parte.text = self.datos['numero_parte']
    
    self.datos['responsables_documentos'] = anvil.server.call('responsables_documentos')
    for key in self.dicc_aux_tipos_documentos.keys():
      if self.label_tipo_documento.text == self.dicc_aux_tipos_documentos[key]:
        if self.datos['id_usuario_erp'] in self.datos['responsables_documentos'][key]:
          self.file_loader_actualizar_documento.visible = True
        
    self.inicializacion_visor_archivo()

  def inicializacion_visor_archivo(self, **event_args):
    archivo = anvil.server.call('obtener_documento_biblioteca_virtual', self.datos)
    if archivo == None:
      self.file_loader_actualizar_documento.text = "SUBIR DOCUMENTO"
    else:
      url = archivo.get_url(False)
      self.iframe = jQuery("<object width='100%' height='800px'>").attr("data",f"{url}#toolbar=0")
      self.column_panel_visor_documento.clear()
      self.iframe.appendTo(self.dom_node)
    
  def file_loader_actualizar_documento_change(self, file, **event_args):
    self.file_loader_actualizar_documento.text = "ACTUALIZAR ARCHIVO"
    if len(self.file_loader_actualizar_documento.files) > 0:
      self.datos['archivo'] = self.file_loader_actualizar_documento.file
      self.datos['numero_parte'] = self.label_numero_parte.text
      for k,v in self.dicc_aux_tipos_documentos.items():
        if v == self.label_tipo_documento.text:
          self.datos['clave'] = k
          break
      self.datos['marca_temporal'] = datetime.now()
      anvil.server.call('subir_archivo_a_biblioteca', self.datos)
      self.raise_event('x-close-alert', value=True)
      #self.inicializacion_visor_archivo()

  def timer_latido_tick(self, **event_args):
    pong = anvil.server.call_s('heartbeat', "ping")
