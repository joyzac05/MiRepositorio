{
    "name": "Nuevo Módulo Odoo 0207",
    "summary": "Ejemplo de módulo: autores y libros (Biblioteca)",
    "version": "1.0.0",
    "category": "Tools",
    "license": "LGPL-3",
    "author": "joyzac05",
    "website": "",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/biblioteca_autor_views.xml",
        "views/biblioteca_libro_views.xml",
        "views/biblioteca_menus.xml",
    ],
    "demo": [
        "demo/biblioteca_demo.xml",
    ],
    "application": True,
    "installable": True,
}

