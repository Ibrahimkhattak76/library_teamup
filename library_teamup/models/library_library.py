from odoo import models, fields


class LibraryLibrary(models.Model):
    _name = 'library.library'
    _description = 'Library'
    # _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'

    name = fields.Char(string='Library Name', required=True, tracking=True)
    street = fields.Char(string='Street')
    street2 = fields.Char(string='Street2')
    city = fields.Char(string='City')
    state_id = fields.Many2one('res.country.state', string='State')
    zip = fields.Char(string='ZIP')
    country_id = fields.Many2one('res.country', string='Country', tracking=True)
    phone = fields.Char(string='Phone', tracking=True)

    library_type = fields.Selection([
        ('internal', 'Internal'),
        ('external', 'External'),
    ], string='Type', required=True, default='internal', tracking=True)

    active = fields.Boolean(default=True)

    book_ids = fields.One2many('library.book', 'library_id', string='Books')
    book_count = fields.Integer(string='Number of Books', compute='_compute_book_count')

    def _compute_book_count(self):
        for library in self:
            library.book_count = len(library.book_ids)

    def action_view_books(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Books',
            'res_model': 'library.book',
            'view_mode': 'list,form',
            'domain': [('library_id', '=', self.id)],
            'context': {'default_library_id': self.id}
        }
