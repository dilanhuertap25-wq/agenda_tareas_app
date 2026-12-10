import flet as ft

from controlador.tarea_controlador import TareaControlador
from modelo.materia_modelo import MateriaModelo
from modelo.tarea_modelo import TareaModelo
from vista.vista_flet import VistaTareas


def main(page: ft.Page):
    vista = VistaTareas(page)
    controlador = TareaControlador(
        TareaModelo(), MateriaModelo(), vista
    )
    controlador.iniciar()


ft.run(main) 