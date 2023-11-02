from ._anvil_designer import BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIALTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL(BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIALTemplate):
  def __init__(self, id_registro_entrada, **properties):
    self.init_components(**properties)

    self.set_event_handler('x-ver_documento_viejo', self.ver_documento_viejo)
    self.repeating_panel_amef.items = []
    self.repeating_panel_instrucciones_empaque.items = []
    self.repeating_panel_instrucciones_internas.items = []
    self.repeating_panel_plan_control.items = []
    self.repeating_panel_diagrama_flujo.items = []

    datos = anvil.server.call('obtener_historial', id_registro_entrada)
    print(datos)
    self.label_fecha_alta.text = datos['ALTA']
    self.repeating_panel_amef.items = datos['amef']
    self.repeating_panel_instrucciones_empaque.items = datos['empaque']
    self.repeating_panel_instrucciones_internas.items = datos['instruccion_interna']
    self.repeating_panel_plan_control.items = datos['plan_control']
    self.repeating_panel_diagrama_flujo.items = datos['diagrama_flujo']

  def ver_documento_viejo(self, datos, **event_args):
    alert(
      content=BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISOR(self.tag),
      title=f"ARCHIVO SUBIDO POR {self.label_usuario_erp.text}\n{self.label_marca_temporal.text}\nNOMBRE DEL ARCHIVO: {self.link_documento.text}",
      large=True
    )
