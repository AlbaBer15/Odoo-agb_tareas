# -*- coding: utf-8 -*-

from odoo import models, fields, api


class Proyecto(models.Model):
     _name = 'agb_tareas.proyecto'
     _description = 'Proyectos'
     _rec_name = 'nombre'

     nombre = fields.Char(string='Nombre del proyecto', required=True, help="Introduce el nombre del proyecto")
     descripcion = fields.Text(string='Descripción', help="Introduce la descripción")
     icono = fields.Binary(string="Imagen")

     tarea_ids = fields.One2many('agb_tareas.tarea', 'proyecto_id', string= 'Tareas del proyecto')
     numero_tareas = fields.Integer(string='Número de tareas', compute='_compute_numero_tareas', store=True)

     @api.depends('tarea_ids')
     def _compute_numero_tareas(self):
         for record in self:
             record.numero_tareas = len(record.tarea_ids)

     _sql_constraints = [
          ('nombre_unico', 'UNIQUE(nombre)', 'El nombre del proyecto debe ser único.'),
     ]
     