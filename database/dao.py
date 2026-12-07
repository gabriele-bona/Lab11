from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_stazioni_by_year(year):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT DISTINCT s.*
                    FROM stazione s, tratta t
                    WHERE (s.id = t.id_stazione1 OR s.id = t.id_stazione2)
                      AND t.anno <= %s
                    ORDER BY s.id ASC"""
        cursor.execute(query, (year,))
        risultato = []
        for row in cursor:
            stazione = Stazione(**row)
            risultato.append(stazione)
        cursor.close()
        conn.close()
        return risultato

    @staticmethod
    def get_tratte_by_year(year):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id_stazione1, id_stazione2
                    FROM tratta
                    WHERE anno <= %s"""
        cursor.execute(query, (year,))
        risultato = []
        for row in cursor:
            risultato.append(row)
        cursor.close()
        conn.close()
        return risultato


