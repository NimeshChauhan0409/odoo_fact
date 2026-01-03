{
    'name' : 'Employee New Request Approvels ',
    'version' : '0.1',
    'license' : 'LGPL-3',
    'summary' : "Employee New Request",
    'category' : 'EmployeeApproverls',
    'sequence' : 1,
    'depends': ['base', 'hr', 'approvals'],
    'data': [
        # 'views/customer_vendor_request.xml',
        # 'views/approval_submit.xml',
        'views/employee_request.xml',
    ],
    'application' : True,
    'installable' : True,
}