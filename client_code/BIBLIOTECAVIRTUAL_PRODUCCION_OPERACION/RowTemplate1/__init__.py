from ._anvil_designer import RowTemplate1Template
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime
from anvil_extras import augment


class RowTemplate1(RowTemplate1Template):
  def __init__(self, **properties):
    self.init_components(**properties)
  
  def cambio_file_loader(self, file_loader):
    if len(file_loader.files) > 0:
      self.parent.parent.parent.parent.parent.raise_event(
        'x-subir_archivo',
        datos = {
          'clave': file_loader.tag,
          'archivo': file_loader.file,
          'numero_parte': self.label_numero_parte.text
        }
      )

  def ver_documento(self, clave):
    self.parent.parent.parent.parent.parent.parent.raise_event(
        'x-visualizar_archivo',
        datos = {
          'clave': clave,
          'numero_parte': self.label_numero_parte.text
        }
    )
  
  def button_accion_click(self, **event_args):
    renglon = anvil.server.call('registro_documentos_numero_parte', self.label_numero_parte.text)
    botones = []
    if renglon['amef'] != None:
      botones.append(("VER AMEF", "amef"))
    if renglon['empaque'] != None:
      botones.append(("VER INSTRUCCIÓN DE EMPAQUE", "empaque"))
    if renglon['instruccion_interna'] != None:
      botones.append(("VER INSTRUCCIÓN INTERNA", "instruccion_interna"))
    if renglon['plan_control'] != None:
      botones.append(("VER PLAN DE CONTROL", "plan_control"))
    if renglon['diagrama_flujo'] != None:
      botones.append(("VER DIAGRAMA DE FLUJO", "diagrama_flujo"))
    respuesta = alert(
      content = "",
      title="ELIGE UNA OPCIÓN",
      buttons = botones,
      dismissible=True
    )
    if respuesta != None:
      self.ver_documento(respuesta)









  










