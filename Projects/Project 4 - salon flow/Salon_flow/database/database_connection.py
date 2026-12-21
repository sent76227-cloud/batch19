import os
import getpass

import mysql.connector


class Database_Class:
    def get_connection(self):
        password = os.getenv("SALONFLOW_DB_PASSWORD")
        if not password:
            password = getpass.getpass("MySQL password for SalonFlow: ")
            if not password:
                raise ConnectionError(
                    "No MySQL password was entered. Start SalonFlow again and enter it."
                )
            os.environ["SALONFLOW_DB_PASSWORD"] = password

        try:
            return mysql.connector.connect(
                host=os.getenv("SALONFLOW_DB_HOST", "localhost"),
                port=int(os.getenv("SALONFLOW_DB_PORT", "3306")),
                user=os.getenv("SALONFLOW_DB_USER", "root"),
                password=password,
                database=os.getenv("SALONFLOW_DB_NAME", "salonflow"),
            )
        except mysql.connector.Error as error:
            if error.errno == 1045:
                message = (
                    "MySQL login failed. Check SALONFLOW_DB_USER and the password "
                    "you entered."
                )
            elif error.errno in (2002, 2003):
                message = (
                    "Cannot reach the MySQL server. Check that MySQL is running "
                    "and SALONFLOW_DB_HOST/SALONFLOW_DB_PORT are correct."
                )
            elif error.errno == 1049:
                message = (
                    "The salonflow database was not found. Check "
                    "SALONFLOW_DB_NAME."
                )
            elif error.errno == 1044:
                message = (
                    "This MySQL user cannot access the configured database. "
                    "Check database permissions."
                )
            else:
                message = "MySQL connection failed: " + str(error)
            raise ConnectionError(message) from error