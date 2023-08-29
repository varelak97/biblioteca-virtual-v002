from ._anvil_designer import PRODUCCION_BIBLIOTECAVIRTUAL_VISORARCHIVOSTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil.js.window import jQuery
from anvil.js import get_dom_node
from ..PRODUCCION_BIBLIOTECAVIRTUAL_REGISTROS import PRODUCCION_BIBLIOTECAVIRTUAL_REGISTROS

class PRODUCCION_BIBLIOTECAVIRTUAL_VISORARCHIVOS(PRODUCCION_BIBLIOTECAVIRTUAL_VISORARCHIVOSTemplate):
  iframe = None
  datos = {}
  def __init__(self, datos, **properties):
    self.init_components(**properties)
    self.datos = datos
    dicc_aux_tipos_documentos = {
      "amef": "AMEF",
      "empaque": "INSTRUCCIÓN DE EMPAQUE",
      "instruccion_interna": "INSTRUCCIÓN INTERNA",
      "plan_control": "PLAN DE CONTROL",
      "diagrama_flujo": "DIAGRAMA DE FLUJO"
    }
    self.label_tipo_documento.text = dicc_aux_tipos_documentos[self.datos['clave']]
    self.label_numero_parte.text = self.datos['numero_parte']
    #self.label_descripcion.text =
    archivo = anvil.server.call('obtener_documento_biblioteca_virtual', self.datos)
    url = archivo.get_url(False)
    self.iframe = jQuery("<iframe width='100%' height='800px'>").attr("src",f"https://drive.google.com/viewerng/viewer?url='{url}'&nodl=1&embedded=true")
    self.iframe.appendTo(get_dom_node(self.column_panel_visor_app_google))
    # Any code you write here will run before the form opens.
