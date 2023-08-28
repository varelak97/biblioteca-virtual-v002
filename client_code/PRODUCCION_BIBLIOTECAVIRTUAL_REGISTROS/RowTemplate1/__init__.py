from ._anvil_designer import RowTemplate1Template
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime

class RowTemplate1(RowTemplate1Template):
  def __init__(self, **properties):
    self.init_components(**properties)

  def subir_archivo(self, clave, archivo):
    bandera = anvil.server.call(
      'subir_archivo_a_biblioteca',
      self.link_numero_parte.text,
      clave,
      archivo
    )
    
  
  def link_amef_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_empaque_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_instruccion_interna_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_plan_control_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_diagrama_flujo_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def cambio_file_loader(self, file_loader):
    if len(file_loader.files) > 0:
      file_loader.text = f"({len(file_loader.files)})"
      self.parent.parent.parent.parent.raise_event(
        'x-subir_archivo',
        datos = {
          'clave': file_loader.tag,
          'archivo': file_loader.file,
          'numero_parte': self.link_numero_parte.text
        }
      )
    else:
      file_loader.text = "SUBIR"

  def file_loader_amef_change(self, file, **event_args):
    if len(self.file_loader_amef.files) > 0:
      self.file_loader_amef.text = f"({len(self.file_loader_amef.files)})"
      self.parent.parent.parent.parent.raise_event(
        'x-subir_archivo',
        datos = {
          'clave': 'amef',
          'archivo': self.file_loader_amef.file,
          'numero_parte': self.link_numero_parte.text
        }
      )
    else:
      self.file_loader_amef.text = "SUBIR"
      

  def file_loader_empaque_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    pass

  def file_loader_instruccion_interna_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    pass

  def file_loader_plan_control_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    pass

  def file_loader_diagrama_flujo_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    pass










