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

