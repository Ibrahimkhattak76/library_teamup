from odoo import models, fields


class LibraryAuthor(models.Model):
    _name = 'library.author'
    _description = 'Library Author'
    _order = 'name'

    name = fields.Char(string='Author Name', required=True)
    active = fields.Boolean(default=True)
    book_ids = fields.One2many('library.book', 'author_id', string='Books')
    book_count = fields.Integer(string='Number of Books', compute='_compute_book_count')

    def _compute_book_count(self):
        for author in self:
            author.book_count = len(author.book_ids)
