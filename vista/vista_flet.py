import flet as ft

ESTATUS = ["pendiente", "en proceso", "terminada"]


class VistaTareas:
    # La vista dibuja la ventana y muestra datos. No usa SQL ni valida reglas.

    def __init__(self, page):
        self.page = page
        self.controlador = None  # el controlador se asigna después
        page.title = "Agenda de tareas"
        page.padding = 20
        page.scroll = ft.ScrollMode.AUTO
        self._crear_controles()
        self._armar_pantalla()

    def _crear_controles(self):
        self.titulo_form = ft.Text(
            "Nueva tarea", size=18, weight=ft.FontWeight.BOLD
        )
        self.dd_materia = ft.Dropdown(label="Materia", width=260)
        self.txt_descripcion = ft.TextField(label="Descripción", width=380)
        self.txt_fecha = ft.TextField(
            label="Fecha de entrega", hint_text="AAAA-MM-DD", width=170
        )
        self.dd_estatus = ft.Dropdown(
            label="Estatus",
            width=170,
            value="pendiente",
            options=[ft.DropdownOption(key=e, text=e) for e in ESTATUS],
        )
        self.btn_guardar = ft.Button(
            content="Guardar tarea",
            icon=ft.Icons.SAVE,
            on_click=lambda e: self.controlador.guardar(),
        )
        self.btn_limpiar = ft.TextButton(
            content="Limpiar", on_click=lambda e: self.controlador.limpiar()
        )
        self.txt_buscar = ft.TextField(
            label="Consultar por fecha", hint_text="AAAA-MM-DD", width=200
        )
        self.btn_buscar = ft.Button(
            content="Consultar",
            icon=ft.Icons.SEARCH,
            on_click=lambda e: self.controlador.consultar_por_fecha(),
        )
        self.btn_todas = ft.TextButton(
            content="Ver todas", on_click=lambda e: self.controlador.ver_todas()
        )
        columnas = [
            "ID", "Materia", "Descripción", "Entrega", "Estatus", "Acciones"
        ]
        self.tabla = ft.DataTable(
            columns=[ft.DataColumn(label=ft.Text(c)) for c in columnas],
            rows=[],
        )

    def _armar_pantalla(self):
                    self.page.add(
            ft.Text("Agenda de tareas", size=26, weight=ft.FontWeight.BOLD),
            self.titulo_form,
            ft.Row([self.dd_materia, self.txt_descripcion], wrap=True),
            ft.Row(
                [self.txt_fecha, self.dd_estatus, self.btn_guardar, self.btn_limpiar],
                wrap=True,
            ),
            ft.Divider(),
            ft.Row([self.txt_buscar, self.btn_buscar, self.btn_todas], wrap=True),
            ft.Row([self.tabla], scroll=ft.ScrollMode.AUTO),
        )

    # ---------- lo que el controlador le pide a la vista ----------
    def cargar_materias(self, materias):
        self.dd_materia.options = [
            ft.DropdownOption(key=str(m["idmateria"]), text=m["nombre"])
            for m in materias
        ]
        self.page.update()

    def obtener_formulario(self):
        return {
            "idmateria": self.dd_materia.value,
            "descripcion": self.txt_descripcion.value,
            "fecha": self.txt_fecha.value,
            "estatus": self.dd_estatus.value,
        }

    def obtener_fecha_busqueda(self):
        return self.txt_buscar.value

    def cargar_formulario(self, tarea):
        self.titulo_form.value = f"Editando la tarea {tarea['idtarea']}"
        self.dd_materia.value = str(tarea["idmateria"])
        self.txt_descripcion.value = tarea["descripcion"]
        self.txt_fecha.value = str(tarea["fecha_entrega"])
        self.dd_estatus.value = tarea["estatus"]
        self.page.update()

    def limpiar_formulario(self):
        self.titulo_form.value = "Nueva tarea"
        self.dd_materia.value = None
        self.txt_descripcion.value = ""
        self.txt_fecha.value = ""
        self.dd_estatus.value = "pendiente"
        self.page.update()

    def mostrar_tareas(self, tareas):
        self.tabla.rows = [self._crear_fila(t) for t in tareas]
        self.page.update()

    def _crear_fila(self, t):
        acciones = ft.Row(
            [
                ft.IconButton(
                    icon=ft.Icons.EDIT,
                    tooltip="Editar",
                    on_click=lambda e: self.controlador.editar(t),
                ),
                ft.IconButton(
                    icon=ft.Icons.DELETE,
                    tooltip="Eliminar",
                    on_click=lambda e: self.controlador.pedir_eliminar(
                        t["idtarea"]
                    ),
                ),
            ]
        )
        return ft.DataRow(
            cells=[
                ft.DataCell(ft.Text(str(t["idtarea"]))),
                ft.DataCell(ft.Text(t["materia"])),
                ft.DataCell(ft.Text(t["descripcion"])),
                ft.DataCell(ft.Text(str(t["fecha_entrega"]))),
                ft.DataCell(ft.Text(t["estatus"])),
                ft.DataCell(acciones),
            ]
        )

    def mostrar_mensaje(self, texto, error=False):
        color = ft.Colors.RED_400 if error else ft.Colors.GREEN_600
        self.page.show_dialog(
            ft.SnackBar(content=ft.Text(texto), bgcolor=color)
        )

    def pedir_confirmacion(self, texto, al_confirmar):
        def aceptar(e):
            self.page.pop_dialog()
            al_confirmar()

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text("Confirmar"),
            content=ft.Text(texto),
            actions=[
                ft.TextButton(
                    content="Cancelar",
                    on_click=lambda e: self.page.pop_dialog(),
                ),
                ft.TextButton(content="Eliminar", on_click=aceptar),
            ],
        )
        self.page.show_dialog(dialogo)