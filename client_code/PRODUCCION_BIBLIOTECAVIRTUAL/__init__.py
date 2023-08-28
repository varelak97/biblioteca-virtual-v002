from ._anvil_designer import PRODUCCION_BIBLIOTECAVIRTUALTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class PRODUCCION_BIBLIOTECAVIRTUAL(PRODUCCION_BIBLIOTECAVIRTUALTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    self.repeating_panel_biblioteca.items = anvil.server.call('obtener_biblioteca_virtual')
