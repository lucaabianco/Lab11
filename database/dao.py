from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        if conn is None:
            raise ConnectionError("Errore nella connessione al database")

        result = {}

        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT * FROM stazione"""

                cursor.execute(query)

                for row in cursor:
                    result[row["id"]] = Stazione(**row)
            finally:
                cursor.close()
        finally:
            conn.close()

        return result

    @staticmethod
    def get_tratte(anno):
        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True, buffered=True)

        query = """
                SELECT *
                FROM tratta
                WHERE anno <= %s
            """

        cursor.execute(query, (anno,))

        for row in cursor:
            result.append(Tratta(**row))

        cursor.close()
        conn.close()
        return result