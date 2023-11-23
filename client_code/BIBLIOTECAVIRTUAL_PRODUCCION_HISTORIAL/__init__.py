from ._anvil_designer import BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIALTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISOR import BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISOR

class BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL(BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIALTemplate):
  datos = {}
  def __init__(self, datos, **properties):
    self.init_components(**properties)
    self.datos = datos
    self.set_event_handler('x-ver_documento_viejo', self.ver_documento_viejo)
    self.repeating_panel_amef.items = []
    self.repeating_panel_instrucciones_empaque.items = []
    self.repeating_panel_instrucciones_internas.items = []
    self.repeating_panel_plan_control.items = []
    self.repeating_panel_diagrama_flujo.items = []
    datos = anvil.server.call('obtener_historial', datos['id_registro_entrada'])
    self.label_fecha_alta.text = datos['ALTA']
    self.repeating_panel_amef.items = datos['amef']
    self.repeating_panel_instrucciones_empaque.items = datos['empaque']
    self.repeating_panel_instrucciones_internas.items = datos['instruccion_interna']
    self.repeating_panel_plan_control.items = datos['plan_control']
    self.repeating_panel_diagrama_flujo.items = datos['diagrama_flujo']
    
    if self.datos['id_usuario_erp'] in [1,18,7, 5]:
      self.flow_panel_amef.visible = True
    if self.datos['id_usuario_erp'] in [1,18,7, 4]:
      self.flow_panel_instrucciones_empaque.visible = True
    if self.datos['id_usuario_erp'] in [1,18,7, 16]:
      self.flow_panel_instrucciones_internas.visible = True
    if self.datos['id_usuario_erp'] in [1,18,7, 9]:
      self.flow_panel_plan_control.visible = True
    if self.datos['id_usuario_erp'] in [1,18,7, 5]:
      self.flow_panel_diagrama_flujo.visible = True

  def ver_documento_viejo(self, datos, **event_args):
    if datos['clave'] == "amef":
      repeating_panel = self.repeating_panel_amef
    elif datos['clave'] == "empaque":
      repeating_panel = self.repeating_panel_instrucciones_empaque
    elif datos['clave'] == "instruccion_interna":
      repeating_panel = self.repeating_panel_instrucciones_internas
    elif datos['clave'] == "plan_control":
      repeating_panel = self.repeating_panel_plan_control
    elif datos['clave'] == "diagrama_flujo":
      repeating_panel = self.repeating_panel_diagrama_flujo
    
    alert(
      content=BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISOR(repeating_panel.items[datos['id_item']]['archivo']),
      title=f"ARCHIVO SUBIDO POR {datos['nombre_usuario']}\n{datos['marca_temporal']}\nNOMBRE DEL ARCHIVO: {datos['nombre_documento']}",
      large=True
    )

  def timer_latido_tick(self, **event_args):
    pong = anvil.server.call_s('heartbeat', "ping")
