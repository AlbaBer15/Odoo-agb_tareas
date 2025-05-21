# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import date
from odoo.exceptions import ValidationError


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
     ], string='Prioridad', tracking=True, default='0', required=True)
     dias_restantes = fields.Integer(string='Días restantes', compute='_compute_dias_restantes', store=True)
     

     proyecto_id = fields.Many2one('agb_tareas.proyecto', string='Proyecto', required=True)
     miembro_id = fields.Many2one('agb_tareas.miembro', string='Asignacion')
     etiqueta_ids = fields.Many2many('agb_tareas.etiqueta', string='Etiquetas')

     @api.depends('fecha_fin')
     def _compute_dias_restantes(self):
          for record in self:
               if record.fecha_fin:
                    record.dias_restantes = (record.fecha_fin - date.today()).days
               else:
                    record.dias_restantes = 0

     @api.constrains('fecha_fin')
     def _check_fecha_fin(self):
          for record in self:
               if record.fecha_fin and record.fecha_fin < date.today():
                    raise ValidationError("La fecha de finalización no puede ser anterior a hoy.")
               
     @api.constrains('proyecto_id', 'miembro_id')
     def _check_proyecto_miembro(self):
          for record in self:
               if not record.proyecto_id or not record.miembro_id:
                         raise ValidationError("Cada tarea debe tener asignado un proyecto y un miembro.")