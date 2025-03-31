# -*- coding: utf-8 -*-
# from odoo import http


# class SgeTareas(http.Controller):
#     @http.route('/sge_tareas/sge_tareas', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/sge_tareas/sge_tareas/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('sge_tareas.listing', {
#             'root': '/sge_tareas/sge_tareas',
#             'objects': http.request.env['sge_tareas.sge_tareas'].search([]),
#         })

#     @http.route('/sge_tareas/sge_tareas/objects/<model("sge_tareas.sge_tareas"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('sge_tareas.object', {
#             'object': obj
#         })

