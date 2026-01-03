{
    'name': "Employee Outdoor",
    'version': "18.0.1.1",
    'license': "LGPL-3",
    'summary': "Employee outdoor wizard",
    'description': "Custom travel package and booking website",
    'category': "Human Resources",
    'sequence': 1,
    'depends': ['base', 'hr', 'mail'],  # ✅ Add dependencies used by your model
    'data': [
        'security/ir.model.access.csv',
        'views/employee_outdoor.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,  # ✅ Recommended for clarity
}
