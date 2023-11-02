from ._anvil_designer import RowTemplate4Template
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil.js.window import jQuery
from anvil.js import get_dom_node
import anvil.js.window

class RowTemplate4(RowTemplate4Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.

  def link_documento_click(self, **event_args):
    """
    alert(
      content=BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISOR(self.tag),
      title=f"ARCHIVO SUBIDO POR {self.label_usuario_erp.text}\n{self.label_marca_temporal.text}\nNOMBRE DEL ARCHIVO: {self.link_documento.text}",
      large=True
    )
    """
    pass
