from ._anvil_designer import RowTemplate4Template
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class RowTemplate4(RowTemplate4Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

  def link_documento_click(self, **event_args):
    self.parent.parent.parent.parent.parent.raise_event(
      'x-ver_documento_viejo',
      datos={
        'id_item': int(self.label_id_item.text) - 1,
        'marca_temporal': self.label_marca_temporal.text,
        'nombre_usuario': self.label_usuario_erp.text,
        'nombre_documento': self.link_documento.text,
        'clave': self.label_clave.text
      }
    )