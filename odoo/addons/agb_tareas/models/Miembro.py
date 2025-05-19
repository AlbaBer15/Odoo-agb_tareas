# -*- coding: utf-8 -*-

from odoo import models, fields, api


class Miembro(models.Model):
     _name = 'agb_tareas.miembro'
     _description = 'Miembros'
     _rec_name = 'nombre'

     nombre = fields.Char(string='Nombre del miembro', required=True, help="Introduce el nombre del miembro")
     correo = fields.Char(string='Correo electrónico')
     puesto = fields.Char(string='Puesto')
     descripcion = fields.Text(string='Descripción', help="Introduce la descripción")
     icono = fields.Binary(string="Imagen")

     tarea_ids = fields.One2many('agb_tareas.tarea', 'miembro_id', string='Tarea asignada')