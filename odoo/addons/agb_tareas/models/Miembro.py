# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import date
from odoo.exceptions import ValidationError

class Miembro(models.Model):
     _name = 'agb_tareas.miembro'
     _description = 'Miembros'
     _rec_name = 'nombre'

     nombre = fields.Char(string='Nombre del miembro', required=True, help="Introduce el nombre del miembro")
     correo = fields.Char(string='Correo electrónico')
     puesto = fields.Char(string='Puesto')
     descripcion = fields.Text(string='Descripción', help="Introduce la descripción")
     icono = fields.Binary(string="Imagen")
     
     fecha_alta = fields.Date(string='Fecha de alta')
     anios_experiencia = fields.Integer(string='Años de experiencia', compute='_compute_anios_experiencia', inverse='_inverse_anios_experiencia', store=True)

     tarea_ids = fields.One2many('agb_tareas.tarea', 'miembro_id', string='Tarea asignada')

     @api.depends('fecha_alta')
     def _compute_anios_experiencia(self):
          for record in self:
               if record.fecha_alta:
                    today = date.today()
                    record.anios_experiencia = max(0, today.year - record.fecha_alta.year)
               else:
                    record.anios_experiencia = 0

     def _inverse_anios_experiencia(self):
          for record in self:
               if record.anios_experiencia:
                    today = date.today()
                    record.fecha_alta = date(today.year - record.anios_experiencia, 1, 1)
               else:
                    record.fecha_alta = False


     _sql_constraints = [
          ('correo_unico', 'UNIQUE(correo)', 'El correo electrónico debe ser único.'),
          ('nombre_unico', 'UNIQUE(nombre)', 'El nombre del miembro debe ser único.'),
     ]

     @api.constrains('fecha_alta')
     def _check_fecha_alta(self):
          for record in self:
               if record.fecha_alta and record.fecha_alta > date.today():
                    raise ValidationError("La fecha de alta no puede ser futura.")