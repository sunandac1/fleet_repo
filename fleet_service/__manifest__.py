{
    'name': 'Fleet Service Manager',
    'version': '17.0.1.0.0',
    'category': 'Fleet',
    'License': "LGPL-3",
    'author': 'Your Name',
    'depends': ['base', 'fleet', 'mail'],
    'data': [
        'data/sequence.xml',
        'security/ir.model.access.csv',
        'views/fleet_service_views.xml',
        'views/fleet_service_menu.xml',
        'views/report.xml',
        'wizard/wizard_fleet.xml',
    ],
    'application': True,
}
