from ._anvil_designer import PRODUCCION_BIBLIOTECAVIRTUAL_VISORARCHIVOSTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil.js.window import jQuery
from anvil.js import get_dom_node
from functools import partial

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
    
    responsables_documentos = anvil.server.call('responsables_documentos')
    for key in dicc_aux_tipos_documentos.keys():
      if self.label_tipo_documento.text == dicc_aux_tipos_documentos[key]:
        if datos['id_usuario_erp'] in responsables_documentos[key]:
          self.file_loader_actualizar_documento.visible = True
        
    archivo = anvil.server.call('obtener_documento_biblioteca_virtual', self.datos)
    url = archivo.get_url(False)
    self.iframe = jQuery("<object width='100%' height='800px'>").attr("data",f"{url}#toolbar=0")
    #self.iframe.appendTo(get_dom_node(self.column_panel_visor_documento))
    self.iframe
    dom_node = get_dom_node(self.column_panel_visor_documento)
    dom_node.addEventListener('contextmenu',partial(self.right_click, sender=self.column_panel_visor_documento))
    self.iframe.appendTo(dom_node)
    
  def right_click(self, e, sender):
    e.preventDefault() # stop the default context menu
    alert('right click')