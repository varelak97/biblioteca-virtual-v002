from ._anvil_designer import BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISORTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil.js.window import jQuery
from anvil.js import get_dom_node
import anvil.js.window

class BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISOR(BIBLIOTECAVIRTUAL_PRODUCCION_HISTORIAL_VISORTemplate):
  def __init__(self, archivo, **properties):
    self.init_components(**properties)
    url = archivo.get_url(False)
    iframe = jQuery("<object width='100%' height='800px'>").attr("data",f"{url}#toolbar=0")
    iframe.appendTo(get_dom_node(self.content_panel))

  def timer_latido_tick(self, **event_args):
    pong = anvil.server.call_s('heartbeat', "ping")
