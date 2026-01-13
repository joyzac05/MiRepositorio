# -*- coding: utf-8 -*-
from odoo import api, fields, models


class BibliotecaLibro(models.Model):
    _name = "biblioteca.libro"
    _description = "Libro"

    name = fields.Char(string="Título", required=True, index=True)
    active = fields.Boolean(default=True)

    autor_id = fields.Many2one(
        comodel_name="biblioteca.autor",
        string="Autor",
        required=True,
        ondelete="restrict",
        index=True,
    )
    fecha_publicacion = fields.Date(string="Fecha de publicación")
    isbn = fields.Char(string="ISBN", copy=False, index=True)
    descripcion = fields.Text(string="Descripción")

    state = fields.Selection(
        selection=[
            ("borrador", "Borrador"),
            ("publicado", "Publicado"),
            ("archivado", "Archivado"),
        ],
        string="Estado",
        default="borrador",
        required=True,
        index=True,
    )

    _sql_constraints = [
        ("isbn_unique", "unique(isbn)", "El ISBN debe ser único."),
    ]

    @api.constrains("isbn")
    def _check_isbn_not_empty_string(self):
        for rec in self:
            if rec.isbn is not None and not rec.isbn.strip():
                rec.isbn = False

