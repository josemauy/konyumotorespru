# ══════════════════════════════════════════════════════════════
# proyecto.py · Ficha 3236582 · SENA CTM Itagüí
# Completá con los datos reales de tu proyecto
# ══════════════════════════════════════════════════════════════

nombre_proyecto = "Konju Motors"           # nombre de tu proyecto
descripcion     = "Compra y venta"           # qué problema resuelve
tecnologias     = ["REACT","HTML","CSS"]           # ["HTML", "Python", "MySQL"]
integrantes     = ["Jose Manuel Urrego Yepes","Juan Manuel Saldarriaga gil"]           # ["Nombre 1", "Nombre 2"]
funcionalidades = ["Login", "Registro", "Reportes","venta","compra"]           # ["Login", "Registro", "Reportes"]


def mostrar_info():
    print(f"Proyecto:      {nombre_proyecto}")
    print(f"Descripción:   {descripcion}")
    print(f"Equipo:        {', '.join(integrantes)}")
    print(f"Tecnologías:   {', '.join(tecnologias)}")
    print(f"Funcionalidades:")
    for f in funcionalidades:
        print(f"  - {f}")


mostrar_info()