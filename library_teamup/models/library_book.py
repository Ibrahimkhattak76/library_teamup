from odoo import models, fields, api


class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Library Book'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'reference_no desc'

    reference_no = fields.Char(
        string='Reference No',
        required=True,
        copy=False,
        readonly=True,
        default='New'
    )
    name = fields.Char(string='Book Name', required=True, tracking=True)
    author_id = fields.Many2one('library.author', string='Author', required=True, tracking=True)
    release_date = fields.Date(string='Release Date', tracking=True)
    language_id = fields.Many2one('library.language', string='Language', tracking=True)
    price = fields.Float(string='Price', tracking=True)
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)
    category_id = fields.Many2one('library.category', string='Category', tracking=True)
    num_pages = fields.Integer(string='Number of Pages')
    attachment_file = fields.Binary(string="Attachment", attachment=True)
    attachment_filename = fields.Char(string="Filename")
    reader_rating = fields.Selection([
        ('1', '★'),
        ('2', '★★'),
        ('3', '★★★'),
        ('4', '★★★★'),
        ('5', '★★★★★'),
    ], string='Reader Rating', tracking=True)
    book_type = fields.Selection([
        ('compulsory', 'Compulsory'),
        ('general', 'General'),
    ], string='Book Type', required=True, default='general', tracking=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('available', 'Available'),
        ('lost', 'Lost'),
    ], string='Status', default='draft', tracking=True)

    description = fields.Text(string='Description')
    active = fields.Boolean(default=True)

    library_id = fields.Many2one('library.library', string='Library')

    @api.model
    def create(self, vals):
        if vals.get('reference_no', 'New') == 'New':
            vals['reference_no'] = self.env['ir.sequence'].next_by_code('library.book') or 'New'
        return super(LibraryBook, self).create(vals)

    def action_available(self):
        self.write({'state': 'available'})

    def action_lost(self):
        self.write({'state': 'lost'})

    def action_reset_to_draft(self):
        self.write({'state': 'draft'})
