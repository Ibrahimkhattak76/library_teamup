{
    'name': 'Library Management System',
    'version': '18.0.1.0.0',
    'category': 'Services/Library',
    'summary': 'This module will help you to manage your library.',
    'description': """
        This Library Management System is designed to automate and streamline the
        various processes involved in managing a library's resources and services.
        It provides librarians and library staff with efficient tools to organize, catalog, track, and maintain a vast 
        collection of books, periodicals, multimedia materials, and other resources. Additionally, it 
        facilitates patron management, circulation, and administrative tasks within the library.
    """,
    'author': 'Teamup4 Solutions',
    'website': 'https://www.teamup4solutions.com',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/library_author_views.xml',
        'views/library_language_views.xml',
        'views/library_category_views.xml',
        'views/library_book_views.xml',
        'views/library_library_views.xml',
        'views/library_menus.xml',
        'report/library_book_report.xml',
        'report/library_library_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
