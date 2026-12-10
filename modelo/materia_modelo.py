from modelo.conexion import obtener_conexion


class MateriaModelo:
    def listar(self):
        sql = "SELECT idmateria, nombre, docente FROM materias ORDER BY idmateria"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql)
                return cursor.fetchall()