from datetime import datetime

import psycopg


def con_manejo_de_errores(metodo):
    # Si la base de datos falla, avisamos en pantalla.
    def envoltura(self, *args):
        try:
            metodo(self, *args)
        except psycopg.errors.ForeignKeyViolation:
            self.vista.mostrar_mensaje("Esa materia no existe.", error=True)
        except psycopg.Error as error:
            self.vista.mostrar_mensaje(
                f"Error de base de datos: {error}", error=True
            )

    return envoltura


class TareaControlador:
    # El controlador recibe los eventos de la vista, valida y llama al modelo.

    def __init__(self, modelo_tarea, modelo_materia, vista):
        self.modelo_tarea = modelo_tarea
        self.modelo_materia = modelo_materia
        self.vista = vista
        self.idtarea_editando = None
        vista.controlador = self

    @con_manejo_de_errores
    def iniciar(self):
        self.vista.cargar_materias(self.modelo_materia.listar())
        self.vista.mostrar_tareas(self.modelo_tarea.listar_todas())

    # ---------- validaciones ----------
    def _convertir_fecha(self, texto):
        try:
            return datetime.strptime(
                (texto or "").strip(), "%Y-%m-%d"
            ).date()
        except ValueError:
            return None

    def _leer_formulario(self):
        f = self.vista.obtener_formulario()
        descripcion = (f["descripcion"] or "").strip()
        fecha = self._convertir_fecha(f["fecha"])

        if not f["idmateria"] or not descripcion or fecha is None:
            self.vista.mostrar_mensaje(
                "Elige la materia, escribe la descripción y una fecha AAAA-MM-DD.",
                error=True,
            )
            return None

        return descripcion, fecha, f["estatus"], int(f["idmateria"])

    # ---------- acciones de la pantalla ----------
    @con_manejo_de_errores
    def guardar(self):
        datos = self._leer_formulario()

        if datos is None:
            return

        if self.idtarea_editando is None:
            self.modelo_tarea.agregar(*datos)
            self.vista.mostrar_mensaje("Tarea agregada.")
        elif self.modelo_tarea.editar(self.idtarea_editando, *datos):
            self.vista.mostrar_mensaje("Tarea actualizada.")
        else:
            self.vista.mostrar_mensaje(
                "Esa tarea ya no existe.", error=True
            )

        self.limpiar()
        self.ver_todas()

    def limpiar(self):
        self.idtarea_editando = None
        self.vista.limpiar_formulario()

    def editar(self, tarea):
        self.idtarea_editando = tarea["idtarea"]
        self.vista.cargar_formulario(tarea)

    def pedir_eliminar(self, idtarea):
        self.vista.pedir_confirmacion(
            f"¿Eliminar la tarea {idtarea}?",
            lambda: self.eliminar(idtarea),
        )

    @con_manejo_de_errores
    def eliminar(self, idtarea):
        if self.modelo_tarea.eliminar(idtarea):
            self.vista.mostrar_mensaje("Tarea eliminada.")

        if idtarea == self.idtarea_editando:
            self.limpiar()

        self.ver_todas()

    @con_manejo_de_errores
    def consultar_por_fecha(self):
        fecha = self._convertir_fecha(
            self.vista.obtener_fecha_busqueda()
        )

        if fecha is None:
            self.vista.mostrar_mensaje(
                "Fecha no válida. Usa AAAA-MM-DD.", error=True
            )
            return

        tareas = self.modelo_tarea.consultar_por_fecha(fecha)
        self.vista.mostrar_tareas(tareas)

        if not tareas:
            self.vista.mostrar_mensaje(
                "No hay tareas para esa fecha."
            )

    @con_manejo_de_errores
    def ver_todas(self):
        self.vista.mostrar_tareas(
            self.modelo_tarea.listar_todas()
        )