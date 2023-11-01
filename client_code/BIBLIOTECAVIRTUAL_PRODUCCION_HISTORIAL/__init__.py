from ._anvil_designer import BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIALTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL(BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIALTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
