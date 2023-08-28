from ._anvil_designer import RowTemplate1Template
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class RowTemplate1(RowTemplate1Template):
  def __init__(self, **properties):
    self.init_components(**properties)

  def subir_archivo(self, clave, archivo):
    pass
  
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

  def file_loader_amef_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    pass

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










