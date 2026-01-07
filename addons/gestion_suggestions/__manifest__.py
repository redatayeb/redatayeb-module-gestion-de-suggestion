{
    'name': 'Gestion des Suggestions',
    'version': '1.0',
    'summary': 'Module simple de gestion des suggestions utilisateurs',
    'description': """
        Permet aux utilisateurs de créer et suivre des suggestions.
    """,
    'author': 'Reda',
    'category': 'Management',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/suggestion_views.xml',
    ],
    'installable': True,
    'application': True,
}
