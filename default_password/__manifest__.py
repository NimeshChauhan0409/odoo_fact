{
    'name' : 'User Default Password',
    'version' : '0.1',
    'license' : 'LGPL-3',
    'summary' : "user default password chnage",
    'category' : 'users password',
    'sequence' : 1,
    'depends': ['base', 'hr', 'hr_attendance', 'hr_holidays', 'hr_expense'],
    'data': [
        # 'security/ir.model.access.csv',
        # 'security/employee_manager_group.xml',
        'views/only_self_rules.xml',
        'views/employee_default_password_user.xml',
        'views/user_default_password.xml'
    ],
    'application' : True,
    'installable' : True,
}
