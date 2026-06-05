from database import connect_db


from datetime import datetime

def create_project(user_email):

    db = connect_db()
    cursor = db.cursor()

    title = input("Project Title: ")

    details = input("Details: ")

    target = input("Target: ")

    if not target.isdigit():

        print("Target must be numeric")
        return

    start = input("Start Date YYYY-MM-DD: ")

    end = input("End Date YYYY-MM-DD: ")

    try:

        start_date = datetime.strptime(start, "%Y-%m-%d")

        end_date = datetime.strptime(end, "%Y-%m-%d")

        if end_date <= start_date:

            print("End date must be after start date")
            return

    except:

        print("Invalid Date Format")
        return

    sql = """

    INSERT INTO projects
    (title,details,target,start_date,end_date,user_email)

    VALUES(%s,%s,%s,%s,%s,%s)

    """

    cursor.execute(

        sql,

        (
            title,
            details,
            target,
            start,
            end,
            user_email
        )

    )

    db.commit()

    print("Project Created Successfully")


def view_projects():

    db = connect_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM projects")

    projects = cursor.fetchall()

    for p in projects:
        print(p)


def edit_project(user_email):

    db = connect_db()
    cursor = db.cursor()

    pid = input("Project ID: ")

    title = input("New Title: ")
    details = input("New Details: ")
    target = input("New Target: ")

    sql = """
    UPDATE projects
    SET title=%s , details=%s , target=%s
    WHERE id=%s AND user_email=%s
    """

    cursor.execute(sql,(title,details,target,pid,user_email))
    db.commit()

    print("Project Updated")


def delete_project(user_email):

    db = connect_db()
    cursor = db.cursor()

    pid = input("Project ID: ")

    sql = "DELETE FROM projects WHERE id=%s AND user_email=%s"

    cursor.execute(sql,(pid,user_email))
    db.commit()

    print("Project Deleted")


def search_by_date():

    db = connect_db()
    cursor = db.cursor()

    date = input("Enter Date YYYY-MM-DD: ")

    sql = "SELECT * FROM projects WHERE start_date = %s"

    cursor.execute(sql, (date,))

    projects = cursor.fetchall()

    if not projects:
        print("No projects found on this date")
    else:
        for p in projects:
            print(p)