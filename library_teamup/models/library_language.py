from odoo import models, fields


class LibraryLanguage(models.Model):
    _name = 'library.language'
    _description = 'Library Language'
    _order = 'name'

    name = fields.Char(string='Language Name', required=True)
    code = fields.Char(string='Language Code', size=5)
    active = fields.Boolean(default=True)
