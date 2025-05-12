#-*-coding: utf-8-*-
from odoo import models, fields, api
class etique(models.Model):
    _name = 'agb_tareas.etiqueta'
    _description = 'Etiquetas'

    nombre = fields.Char(string='Nombre de la etiqueta', required=True, help="Introduce el nombre de la etiqueta")

    tarea_ids = fields.Many2many('agb_tareas.tarea', string='Tareas asociadas')
