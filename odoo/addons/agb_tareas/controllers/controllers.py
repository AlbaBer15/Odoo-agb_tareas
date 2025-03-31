# -*- coding: utf-8 -*-
# from odoo import http


# class AgbTareas(http.Controller):
#     @http.route('/agb_tareas/agb_tareas', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/agb_tareas/agb_tareas/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('agb_tareas.listing', {
#             'root': '/agb_tareas/agb_tareas',
#             'objects': http.request.env['agb_tareas.agb_tareas'].search([]),
#         })

#     @http.route('/agb_tareas/agb_tareas/objects/<model("agb_tareas.agb_tareas"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('agb_tareas.object', {
#             'object': obj
#         })

