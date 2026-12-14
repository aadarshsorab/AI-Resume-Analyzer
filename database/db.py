
import mysql.connector
from config import DB_CONFIG


def get_db_connection():

    try:
        connection = mysql.connector.connect(**DB_CONFIG)

        if connection.is_connected():
            return connection

    except mysql.connector.Error as error:
        print("Database connection failed:", error)
        raise


def save_analysis(resume_filename, job_description, result):

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO analysis_history (
                resume_filename,
                job_description,
                match_score,
                skill_score,
                text_score,
                matched_skills,
                missing_skills
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            resume_filename,
            job_description,
            result["final_score"],
            result["skill_score"],
            result["text_score"],
            ", ".join(result["matched_skills"]),
            ", ".join(result["missing_skills"])
        )

        cursor.execute(query, values)
        connection.commit()

        return cursor.lastrowid

    except mysql.connector.Error:
        connection.rollback()
        raise

    finally:
        if cursor:
            cursor.close()

        if connection.is_connected():
            connection.close()



def get_analysis_history():

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                id,
                resume_filename,
                match_score,
                skill_score,
                text_score,
                matched_skills,
                missing_skills,
                created_at
            FROM analysis_history
            ORDER BY created_at DESC
        """

        cursor.execute(query)

        records = cursor.fetchall()

        return records

    finally:
        if cursor:
            cursor.close()

        if connection.is_connected():
            connection.close()



def get_dashboard_stats():

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                COUNT(*) AS total_resumes,
                COALESCE(AVG(match_score), 0) AS average_score,
                COALESCE(MAX(match_score), 0) AS highest_score
            FROM analysis_history
        """

        cursor.execute(query)

        stats = cursor.fetchone()

        stats["average_score"] = round(float(stats["average_score"]), 2)
        stats["highest_score"] = round(float(stats["highest_score"]), 2)

        return stats

    finally:
        if cursor:
            cursor.close()

        if connection.is_connected():
            connection.close()



def get_analysis_by_id(analysis_id):

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM analysis_history
            WHERE id = %s
        """

        cursor.execute(query, (analysis_id,))

        record = cursor.fetchone()

        return record

    finally:
        if cursor:
            cursor.close()

        if connection.is_connected():
            connection.close()


def delete_analysis(analysis_id):

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM analysis_history
            WHERE id = %s
        """

        cursor.execute(query, (analysis_id,))

        connection.commit()

        return cursor.rowcount > 0

    except mysql.connector.Error:
        connection.rollback()
        raise

    finally:
        if cursor:
            cursor.close()

        if connection.is_connected():
            connection.close()
