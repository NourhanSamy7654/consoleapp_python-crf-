import re
import random
import bcrypt

from colorama import Fore, Style, init
from database import connect_db

init(autoreset=True)


# =========================
# Email Validation
# =========================

def validate_email(email):

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    return re.match(pattern, email)


# =========================
# Egyptian Phone Validation
# =========================

def validate_phone(phone):

    pattern = r"^01[0125][0-9]{8}$"

    return re.match(pattern, phone)


# =========================
# Register
# =========================

def register():

    db = connect_db()
    cursor = db.cursor()

    first = input("First Name: ")
    last = input("Last Name: ")

    email = input("Email: ")

    # validate email
    if not validate_email(email):

        print(Fore.RED + "Invalid Email")
        return

    # check duplicate email
    check_sql = "SELECT * FROM users WHERE email=%s"

    cursor.execute(check_sql, (email,))

    existing_user = cursor.fetchone()

    if existing_user:

        print(Fore.RED + "Email already exists")
        return

    password = input("Password: ")

    confirm = input("Confirm Password: ")

    # confirm password
    if password != confirm:

        print(Fore.RED + "Passwords do not match")
        return

    phone = input("Phone: ")

    # validate egyptian phone
    if not validate_phone(phone):

        print(Fore.RED + "Invalid Egyptian phone number")
        return

    # password hashing
    hashed_password = bcrypt.hashpw(
        password.encode('utf-8'),
        bcrypt.gensalt()
    ).decode('utf-8')

    # activation code
    activation_code = str(random.randint(1000, 9999))

    sql = """
    INSERT INTO users
    (
        first_name,
        last_name,
        email,
        password,
        phone,
        is_active,
        activation_code
    )

    VALUES(%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(sql, (

        first,
        last,
        email,
        hashed_password,
        phone,
        False,
        activation_code

    ))

    db.commit()

    print(Fore.GREEN + "User Registered Successfully")

    print(
        Fore.YELLOW +
        f"Your Activation Code Is: {activation_code}"
    )


# =========================
# Activate Account
# =========================

def activate_account():

    db = connect_db()
    cursor = db.cursor()

    email = input("Enter Your Email: ")

    code = input("Enter Activation Code: ")

    sql = """
    SELECT * FROM users
    WHERE email=%s
    AND activation_code=%s
    """

    cursor.execute(sql, (email, code))

    user = cursor.fetchone()

    if user:

        update_sql = """
        UPDATE users
        SET is_active=True
        WHERE email=%s
        """

        cursor.execute(update_sql, (email,))

        db.commit()

        print(Fore.GREEN + "Account Activated Successfully")

    else:

        print(Fore.RED + "Invalid Activation Code")


# =========================
# Login
# =========================

def login():

    db = connect_db()
    cursor = db.cursor()

    email = input("Email: ")

    password = input("Password: ")

    sql = """
    SELECT * FROM users
    WHERE email=%s
    AND is_active=True
    """

    cursor.execute(sql, (email,))

    user = cursor.fetchone()

    if user:

        stored_password = user[4]

        if bcrypt.checkpw(
            password.encode('utf-8'),
            stored_password.encode('utf-8')
        ):

            print(Fore.GREEN + "Login Successful")

            return email

        else:

            print(Fore.RED + "Wrong Password")

            return None

    else:

        print(
            Fore.RED +
            "Invalid Login Or Account Not Activated"
        )

        return None