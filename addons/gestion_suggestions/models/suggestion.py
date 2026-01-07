from odoo import models, fields

class Suggestion(models.Model):
    _name = 'gestion.suggestion'
    _description = 'Suggestion Utilisateur'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    title = fields.Char(string="Titre", required=True, tracking=True)
    description = fields.Text(string="Description")
    user_id = fields.Many2one(
        'res.users',
        string="Utilisateur",
        default=lambda self: self.env.user,
        readonly=True,
        tracking=True
    )
    date_creation = fields.Datetime(
        string="Date de création",
        default=fields.Datetime.now,
        readonly=True
    )
    date_solved = fields.Datetime(
        string="Date de résolution",
        readonly=True
    )
    state = fields.Selection(
        [
            ('new', 'Nouveau'),
            ('in_progress', 'En cours'),
            ('done', 'Traité'),
            ('canceled', 'Annulé')
        ],
        string="Statut",
        default='new',
        tracking=True,
        group_expand='_expand_states'
    )
    priority = fields.Selection(
        [
            ('0', 'Faible'),
            ('1', 'Moyenne'),
            ('2', 'Haute'),
            ('3', 'Très Haute')
        ],
        string="Priorité",
        default='0',
        tracking=True
    )
    rating = fields.Selection(
        [
            ('0', 'Aucune'),
            ('1', 'Mauvais'),
            ('2', 'Moyen'),
            ('3', 'Bon'),
            ('4', 'Très bon'),
            ('5', 'Excellent')
        ],
        string="Satisfaction",
        default='0',
        tracking=True
    )
    response = fields.Text(string="Réponse Administrator", tracking=True)

    def action_confirm(self):
        for rec in self:
            rec.state = 'in_progress'

    def action_done(self):
        for rec in self:
            rec.state = 'done'
            rec.date_solved = fields.Datetime.now()

    def action_cancel(self):
        for rec in self:
            rec.state = 'canceled'

    def action_reset(self):
        for rec in self:
            rec.state = 'new'
            rec.date_solved = False

    def _expand_states(self, states, domain, order):
        return [key for key, val in type(self).state.selection]
