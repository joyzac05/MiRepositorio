# -*- coding: utf-8 -*-
from odoo import api, fields, models


class BibliotecaAutor(models.Model):
    _name = "biblioteca.autor"
    _description = "Autor"

    name = fields.Char(string="Nombre", required=True, index=True)
    active = fields.Boolean(default=True)

    libro_ids = fields.One2many(
        comodel_name="biblioteca.libro",
        inverse_name="autor_id",
        string="Libros",
    )
    libro_count = fields.Integer(string="Nº Libros", compute="_compute_libro_count", store=True)

    @api.depends("libro_ids")
    def _compute_libro_count(self):
        for autor in self:
            autor.libro_count = len(autor.libro_ids)

