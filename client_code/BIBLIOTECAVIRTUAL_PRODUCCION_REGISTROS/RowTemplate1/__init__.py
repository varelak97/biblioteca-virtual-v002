from ._anvil_designer import RowTemplate1Template
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime
from anvil_extras import augment


class RowTemplate1(RowTemplate1Template):
  def __init__(self, **properties):
    self.init_components(**properties)
  
  def cambio_file_loader(self, file_loader):
    if len(file_loader.files) > 0:
      self.parent.parent.parent.parent.parent.raise_event(
        'x-subir_archivo',
        datos = {
          'clave': file_loader.tag,
          'archivo': file_loader.file,
          'numero_parte': self.label_numero_parte.text
        }
      )

  def ver_documento(self, clave):
    self.parent.parent.parent.parent.parent.raise_event(
        'x-visualizar_archivo',
        datos = {
          'clave': clave,
          'numero_parte': self.label_numero_parte.text
        }
    )

  def subir_archivo(self, file_loader):
    id_usuario_erp = self.parent.parent.parent.parent.parent.datos['id_usuario_erp']
    responsables_documentos = anvil.server.call('responsables_documentos')
    if id_usuario_erp in responsables_documentos[file_loader.tag]:
      if file_loader.tag == 'amef':
        augment.add_event(self.file_loader_amef, 'click')
      elif file_loader.tag == 'empaque':
        augment.add_event(self.file_loader_amef, 'click')
      elif file_loader.tag == 'instruccion_interna':
        augment.add_event(self.file_loader_amef, 'click')
      elif file_loader.tag == 'plan_control':
        augment.add_event(self.file_loader_amef, 'click')
      elif file_loader.tag == 'diagrama_flujo':
        augment.add_event(self.file_loader_amef, 'click')
        #self.banderas[file_loader.tag] = True
      file_loader.trigger('click')
    else:
      dicc_aux_tipos_documentos = {
        "amef": "AMEF",
        "empaque": "INSTRUCCIÓN DE EMPAQUE",
        "instruccion_interna": "INSTRUCCIÓN INTERNA",
        "plan_control": "PLAN DE CONTROL",
        "diagrama_flujo": "DIAGRAMA DE FLUJO"
      }
      Notification(
        message = f'No cuentas con autorización para carga de documentos del tipo "{dicc_aux_tipos_documentos[file_loader.tag]}"',
        title="ACCIÓN DENEGADA",
        style="danger",
        timeout=3
      ).show()
  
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

  def button_amef_click(self, **event_args):
    self.subir_archivo(self.file_loader_amef)

  def button_empaque_click(self, **event_args):
    self.subir_archivo(self.file_loader_empaque)

  def button_instruccion_interna_click(self, **event_args):
    self.subir_archivo(self.file_loader_instruccion_interna)

  def button_plan_control_click(self, **event_args):
    self.subir_archivo(self.file_loader_plan_control)

  def button_diagrama_flujo_click(self, **event_args):
    self.subir_archivo(self.file_loader_diagrama_flujo)








  










