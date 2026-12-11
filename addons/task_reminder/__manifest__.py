{
    'name': 'Task Reminder',
    'version': '18.0.1.0.0',
    'summary': 'Personal tasks with tags, offers and hourly deadline reminders',
    'author': 'Lawrence Perez',
    'website': 'https://github.com/Eloquade/Odoo-Task-Reminder-Module',
    'category': 'Productivity',
    'depends': ['base'],
    'data': [
        'views/task_views.xml',
        'views/task_offer.xml',
        'views/task_tag.xml',
        'views/personal_task_views.xml',
        'templates/task_qweb.xml',
        'data/reminder_cron.xml',
        'security/ir.model.access.csv'
    ],
    'images': ['static/description/icon.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
