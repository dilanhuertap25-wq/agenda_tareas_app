from modelo.conexion import obtener_conexion

CONSULTA_BASE = (
    "SELECT t.idtarea, t.descripcion, t.fecha_entrega, t.estatus, "
    "t.idmateria, m.nombre AS materia "
    "FROM tareas t JOIN materias m ON m.idmateria = t.idmateria "
)


class TareaModelo:
    def agregar(self, descripcion, fecha_entrega, estatus, idmateria):
        sql = (
            "INSERT INTO tareas (descripcion, fecha_entrega, estatus, idmateria) "
            "VALUES (%s, %s, %s, %s)"
        )
        with obtener_conexion() as conexion:
            conexion.execute(sql, (descripcion, fecha_entrega, estatus, idmateria))

    def editar(self, idtarea, descripcion, fecha_entrega, estatus, idmateria):
        sql = (
            "UPDATE tareas SET descripcion = %s, fecha_entrega = %s, "
            "estatus = %s, idmateria = %s WHERE idtarea = %s"
        )
        with obtener_conexion() as conexion:
            cursor = conexion.execute(
                sql, (descripcion, fecha_entrega, estatus, idmateria, idtarea)
            )
            return cursor.rowcount > 0

    def eliminar(self, idtarea):
        with obtener_conexion() as conexion:
            cursor = conexion.execute(
                "DELETE FROM tareas WHERE idtarea = %s", (idtarea,)
            )
            return cursor.rowcount > 0

    def consultar_por_fecha(self, fecha):
        sql = CONSULTA_BASE + "WHERE t.fecha_entrega = %s ORDER BY t.idtarea"
        with obtener_conexion() as conexion:
            return conexion.execute(sql, (fecha,)).fetchall()

    def listar_todas(self):
        sql = CONSULTA_BASE + "ORDER BY t.fecha_entrega, t.idtarea"
        with obtener_conexion() as conexion:
            return conexion.execute(sql).fetchall()