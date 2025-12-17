from odoo import models, fields


class LibraryCategory(models.Model):
    _name = 'library.category'
    _description = 'Library Category'
    _order = 'name'

    name = fields.Char(string='Category Name', required=True)
    active = fields.Boolean(default=True)
    book_ids = fields.One2many('library.book', 'category_id', string='Books')
