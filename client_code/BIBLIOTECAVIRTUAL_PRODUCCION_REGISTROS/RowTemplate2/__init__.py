from ._anvil_designer import RowTemplate2Template
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class RowTemplate2(RowTemplate2Template):
  equipo_de_trabajo = []
  def __init__(self, **properties):
    self.init_components(**properties)
    
  def ver_documento(self, clave):
    self.parent.parent.parent.parent.raise_event(
        'x-visualizar_archivo',
        datos = {
          'clave': clave,
          'numero_parte': self.label_numero_parte.text,
          'recargar_registros': False
        }
    )
    
  def link_amef_click(self, **event_args):
    if self.check_box_amef.checked or self.parent.parent.parent.parent.datos['id_usuario_erp'] in anvil.server.call('responsables_documentos')['amef']:
      self.ver_documento('amef')
    else:
      Notification("No hay documento AMEF almacenado ni cuentas con privilegio para ingresar uno nuevo.", style="danger", timeout=3).show()

  def link_empaque_click(self, **event_args):
    if self.check_box_empaque.checked  or self.parent.parent.parent.parent.datos['id_usuario_erp'] in anvil.server.call('responsables_documentos')['empaque']:
      self.ver_documento('empaque')
    else:
      Notification("No hay documento de INSTRUCCIÓN DE EMPAQUE almacenado ni cuentas con privilegio para ingresar uno nuevo.", style="danger", timeout=3).show()

  def link_instruccion_interna_click(self, **event_args):
    if self.check_box_instruccion_interna.checked or self.parent.parent.parent.parent.datos['id_usuario_erp'] in anvil.server.call('responsables_documentos')['instruccion_interna']:
      self.ver_documento('instruccion_interna')
    else:
      Notification("No hay documento de INSTRUCCIÓN INTERNA almacenado ni cuentas con privilegio para ingresar uno nuevo.", style="danger", timeout=3).show()

  def link_plan_control_click(self, **event_args):
    if self.check_box_plan_control.checked  or self.parent.parent.parent.parent.datos['id_usuario_erp'] in anvil.server.call('responsables_documentos')['plan_control']:
      self.ver_documento('plan_control')
    else:
      Notification("No hay documento de PLAN DE CONTROL almacenado ni cuentas con privilegio para ingresar uno nuevo.", style="danger", timeout=3).show()

  def link_diagrama_flujo_click(self, **event_args):
    if self.check_box_diagrama_flujo.checked or self.parent.parent.parent.parent.datos['id_usuario_erp'] in anvil.server.call('responsables_documentos')['diagrama_flujo']:
      self.ver_documento('diagrama_flujo')
    else:
      Notification("No hay documento de DIAGRAMA DE FLUJO almacenado ni cuentas con privilegio para ingresar uno nuevo.", style="danger", timeout=3).show()

  def button_historial_click(self, **event_args):
    self.parent.parent.parent.parent.raise_event(
      'x-visualizar_historial',
      datos = {
        'id_registro_entrada': int(self.label_id_registro_entrada.text),
        'numero_parte': self.label_numero_parte.text,
        'descripcion': self.label_descripcion_ensel.text
      }
    )

  def form_show(self, **event_args):
    if self.parent.parent.parent.parent.datos['id_usuario_erp'] in [1,18,4,5,7,9,16]:
      self.button_historial.visible = True
