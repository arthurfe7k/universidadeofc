import pymysql


class MySQL:
    def __init__(self, host='localhost', user='root', password='', database='universidade'):
        self.host = host
        self.user = user
        self.password = password    
        self.database = database
        self.connection = None

    def connect(self):
        try:
            self.connection = pymysql.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                cursorclass=pymysql.cursors.DictCursor
            )
        except Exception as e:
            print(f"Erro ao conectar ao banco: {e}")

    def disconnect(self):
        if self.connection:
            self.connection.close()
            self.connection = None

    def execute_query(self, query, parameters=None):
        if not self.connection:
            print("Conexão com banco não iniciada.")
            return None

        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, parameters)

                # SELECT
                if cursor.description:
                    return cursor.fetchall()

                # INSERT / UPDATE / DELETE
                self.connection.commit()
                return cursor.rowcount

        except Exception as e:
            self.connection.rollback()
            print(f"Erro ao executar query: {e}")
            return None
