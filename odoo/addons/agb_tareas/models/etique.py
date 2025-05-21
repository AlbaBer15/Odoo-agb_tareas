#-*-coding: utf-8-*-
from odoo import models, fields, api
class etique(models.Model):
    _name = 'agb_tareas.etiqueta'
    _description = 'Etiquetas'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre de la etiqueta', required=True, help="Introduce el nombre de la etiqueta")
    color = fields.Integer(string='Color')
    numero_tareas = fields.Integer(string='Número de tareas', compute='_compute_numero_tareas', store=True)


    tarea_ids = fields.Many2many('agb_tareas.tarea', string='Tareas asociadas')

    @api.depends('tarea_ids')
    def _compute_numero_tareas(self):
        for record in self:
            record.numero_tareas = len(record.tarea_ids)
