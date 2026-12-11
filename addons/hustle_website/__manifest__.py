{
    'name': 'Hustle Website Module',
    'version': '18.0',
    'summary': 'Static landing, login and register pages served as Odoo website routes',
    'description': 'Ports a static HTML template into Odoo website controllers and QWeb views.',
    'license': 'LGPL-3',
    'author': 'Lawrence Perez',
    'category': 'Website',
    'depends': ['base', 'website'],
    'data': [
        'views/main.xml',
        'views/404.xml',
        'views/contact.xml',
        'views/index.xml',
        'views/login.xml',
        'views/password-reset.xml',
        'views/register.xml',

        # Add for access control for the defined models
        # 'security/ir.model.access.csv',
    ],
    'assets': {
        'web.assets_frontend': [
            # CSS files
            # 'hustle_website/static/src/css/global.css',

            # JS files
            # 'hustle_website/static/src/js/counter.js',
        ],
    },
    'installable': True,
    'application': True,
}