# -*- coding: utf-8 -*-

from odoo import models, fields, api


class Tarea(models.Model):
     _name = 'agb_tareas.tarea'
     _description = 'Tareas'
     _inherit = ['mail.thread', 'mail.activity.mixin']
     _rec_name = 'nombre'

     nombre = fields.Char(string='Nombre de la tarea', required=True, tracking=True, help="Introduce el nombre de la tarea")
     fecha_fin = fields.Date(string='Fecha finalización ', tracking=True, required=True)
     descripcion = fields.Text(string='Descripción', help="Introduce la descripción")
     estado = fields.Selection([
          ('backlog', 'Backlog'),
          ('todo', 'To do'),
          ('inprogress', 'In progress'),
          ('testing', 'Testing'),
          ('done', 'Done')
     ], string="Estado de tarea", tracking=True, default='backlog')
     prioridad = fields.Selection([
          ('0', 'Baja'),
          ('1', 'Media'),
          ('2', 'Alta'),
          ('3', 'Urgente')
     ], string='Prioridad', tracking=True, default='0')

     

     proyecto_id = fields.Many2one('agb_tareas.proyecto', string='Proyecto', required=True)
     miembro_id = fields.Many2one('agb_tareas.miembro', string='Asignacion')
     etiqueta_ids = fields.Many2many('agb_tareas.etiqueta', string='Etiquetas')

