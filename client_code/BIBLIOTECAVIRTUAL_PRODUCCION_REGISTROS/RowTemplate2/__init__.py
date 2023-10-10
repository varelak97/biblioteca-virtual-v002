from ._anvil_designer import RowTemplate2Template
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class RowTemplate2(RowTemplate2Template):
  def __init__(self, **properties):
    self.init_components(**properties)

  def ver_documento(self, clave):
    self.parent.parent.parent.parent.parent.parent.raise_event(
        'x-visualizar_archivo',
        datos = {
          'clave': clave,
          'numero_parte': self.label_numero_parte.text
        }
    )
    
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



