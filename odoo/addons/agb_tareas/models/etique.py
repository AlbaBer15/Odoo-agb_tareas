#-*-coding: utf-8-*-
from odoo import models, fields, api
class etique(models.Model):
    _name = 'agb_tareas.etiqueta'
    _description = 'Etiquetas'
    _rec_name = 'nombre'
    nombre = fields.Char(string='Nombre de la etiqueta', required=True, help="Introduce el nombre de la etiqueta")
    color = fields.Integer(string='Color')
    tarea_ids = fields.Many2many('agb_tareas.tarea', string='Tareas asociadas')
