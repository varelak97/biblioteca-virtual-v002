from ._anvil_designer import RowTemplate1Template
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime

class RowTemplate1(RowTemplate1Template):
  id_usuario_erp = None
  responsables_documentos = []
  
  def __init__(self, **properties):
    self.init_components(**properties)
        
  
  def cambio_file_loader(self, file_loader):
    if len(file_loader.files) > 0:
      file_loader.text = f"({len(file_loader.files)})"
      self.parent.parent.parent.parent.raise_event(
        'x-subir_archivo',
        datos = {
          'clave': file_loader.tag,
          'archivo': file_loader.file,
          'numero_parte': self.link_numero_parte.text
        }
      )
    else:
      file_loader.text = "SUBIR"

  def ver_documento(self, clave):
    self.parent.parent.parent.parent.raise_event(
        'x-visualizar_archivo',
        datos = {
          'clave': clave,
          'numero_parte': self.link_numero_parte.text
        }
    )
    
  def file_loader_amef_change(self, file, **event_args):
    self.cambio_file_loader(self.file_loader_amef)

  def file_loader_empaque_change(self, file, **event_args):
    self.cambio_file_loader(self.file_loader_empaque)

  def file_loader_instruccion_interna_change(self, file, **event_args):
    self.cambio_file_loader(self.file_loader_instruccion_interna)

  def file_loader_plan_control_change(self, file, **event_args):
    self.cambio_file_loader(self.file_loader_plan_control)

  def file_loader_diagrama_flujo_change(self, file, **event_args):
    self.cambio_file_loader(self.file_loader_diagrama_flujo)
  
  def link_amef_click(self, **event_args):
    self.ver_documento('amef')

  def link_empaque_click(self, **event_args):
    self.ver_documento('empaque')

  def link_instruccion_interna_click(self, **event_args):
    self.ver_documento('instruccion_interna')

  def link_plan_control_click(self, **event_args):
    self.ver_documento('plan_control')

  def link_diagrama_flujo_click(self, **event_args):
    self.ver_documento('diagrama_flujo')

  def form_show(self, **event_args):
    self.id_usuario_erp = self.parent.parent.parent.parent.datos['id_usuario_erp']
    self.responsables_documentos = anvil.server.call('responsables_documentos')
    """
    dicc_aux_tipos_documentos = {
      "amef": self.file_loader_amef,
      "empaque": self.file_loader_empaque,
      "instruccion_interna": self.file_loader_instruccion_interna,
      "plan_control": self.file_loader_plan_control,
      "diagrama_flujo": self.file_loader_diagrama_flujo
    }
    for key in dicc_aux_tipos_documentos.keys():
      if id_usuario_erp in responsables_documentos[key]:
        dicc_aux_tipos_documentos[key].visible = True
    """
  
  def link_numero_parte_click(self, **event_args):
    botones = []
    if not self.link_amef.visible and id_usuario_erp in responsables_documentos['amef']:
      botones.append(("SUBIR AMEF", "SUBIR AMEF"))
    if not self.link_empaque.visible and id_usuario_erp in responsables_documentos['empaque']:
      botones.append(("SUBIR INSTRUCCIONES DE EMPAQUE", "SUBIR INSTRUCCIONES DE EMPAQUE"))
    if not self.link_instruccion_interna.visible and id_usuario_erp in responsables_documentos['instruccion_interna']:
      botones.append(("SUBIR INSTRUCCIÓN INTERNA", "SUBIR INSTRUCCIÓN INTERNA"))
    if not self.link_plan_control.visible and id_usuario_erp in responsables_documentos['plan_control']:
      botones.append(("SUBIR PLAN DE CONTROL", "SUBIR PLAN DE CONTROL"))
    if not self.link_diagrama_flujo.visible and id_usuario_erp in responsables_documentos['diagrama_flujo']:
      botones.append(("SUBIR DIAGRAMA DE FLUJO", "SUBIR DIAGRAMA DE FLUJO"))
    if len(botones) == 0:
      Notification(f"No hay opciones disponibles para {self.link_numero_parte.text}").show()
    else:
      respuesta = alert(
        content="Elige una opcion:",
        title=f"{self.link_numero_parte.text}",
        buttons = botones
      )
      if respuesta != None:
        if respuesta == "SUBIR AMEF":
          



  










