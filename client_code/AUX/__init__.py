from ._anvil_designer import AUXTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class AUX(AUXTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.

  def button_1_click(self, **event_args):
    
    info_productos = {
      'numero_parte': str(self.text_area_1.text).split('\n'),
      'categoria': str(self.text_area_2.text).split('\n'),
      'tipo': str(self.text_area_3.text).split('\n'),
      'descripcion_ensel': str(self.text_area_4.text).split('\n'),
      'descripcion_cliente': str(self.text_area_5.text).split('\n'),
      'revision': str(self.text_area_6.text).split('\n')
    }
    tabla = []
    for i in range(len(info_productos['numero_parte'])):
      renglon = {
        'numero_parte': info_productos['numero_parte'][i].strip(),
        'categoria': info_productos['categoria'][i].strip(),
        'tipo': info_productos['tipo'][i].strip(),
        'descripcion_ensel': info_productos['descripcion_ensel'][i].strip(),
        'clientes': [{
          'id_cliente': 15,
          'descripcion': info_productos['descripcion_cliente'][i].strip(),
          'revision': info_productos['revision'][i].strip()
        }]
      }
      tabla.append(renglon)
    for renglon in tabla:
      for k,v in renglon.items():
        print(f"{k}: {v}")
    anvil.server.call('aux',tabla)