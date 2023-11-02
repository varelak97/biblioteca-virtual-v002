from ._anvil_designer import PRINCIPALTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS import BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS
from ..BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS_copy import BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS_copy
from ..BIBLIOTECAVIRTUAL_PRODUCCION_OPERACION import BIBLIOTECAVIRTUAL_PRODUCCION_OPERACION

class PRINCIPAL(PRINCIPALTemplate):
  datos = {}
  form_activo = None
  def __init__(self, datos, **properties):
    self.init_components(**properties)
    self.content_panel.visible = False
    self.datos = datos

  def actualizar_form_activo(self, datos, **event_args):
    if datos['clave_form'] == 'BIBLIOTECAVIRTUAL_PRODUCCION_OPERACION':
      self.abrir_form(BIBLIOTECAVIRTUAL_PRODUCCION_OPERACION(datos))
    if datos['clave_form'] == 'BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS':
      if self.datos['id_usuario_erp'] == 1:
        self.abrir_form(BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS_copy(datos))
      else:
        self.abrir_form(BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS(datos))

  def abrir_form(self, form_de_interes):
    try: #Se utiliza un try porque la primera vez que se abre el form RECUERSOS_HUMANOS no tiene ningún form hijo cargado, entonces levantará un error.
      self.form_activo.remove_from_parent()
    except: #no se necesita para manejar el error, pero el 'except' es obligado a estar cuando se usa un try. ¡NO BORRAR!
      pass
    self.form_activo = form_de_interes
    self.add_component(self.form_activo)

  def link_nav_biblioteca_virtual_click(self, **event_args):
    self.datos['clave_form'] = "BIBLIOTECAVIRTUAL_PRODUCCION_REGISTROS"
    """
    #CÓDIGO PARA PRUEBAS (DOCUMENTAR SIGUIENTE IF UNA VEZ FINALIZADAS):
    if self.datos['id_usuario_erp'] == 1:
      self.datos['clave_form'] = "BIBLIOTECAVIRTUAL_PRODUCCION_OPERACION"
    """
    self.actualizar_form_activo(self.datos)