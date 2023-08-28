from ._anvil_designer import PRODUCCION_BIBLIOTECAVIRTUALTemplate
from anvil import *

class PRODUCCION_BIBLIOTECAVIRTUAL(PRODUCCION_BIBLIOTECAVIRTUALTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    #self.repeating_panel_biblioteca.items =
