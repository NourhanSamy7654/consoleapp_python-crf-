from auth import register, login,activate_account
from project import create_project, view_projects, edit_project, delete_project, search_by_date


while True:

    print("\nCrowdfunding App")
    print("1 Register")
    print("2 Login")
    print("3 Activate account")
    print("4 Exit")

    choice = input("Choose: ")

    if choice == "1":
        register()

    elif choice == "2":

        user = login()

        if user:

            while True:

                print("\n1 Create Project")
                print("2 View Projects")
                print("3 Edit Project")
                print("4 Delete Project")
                print("5 Search By Date")
                print("6 Logout")

                c = input("Choose: ")

                if c == "1":
                    create_project(user)

                elif c == "2":
                    view_projects()

                elif c == "3":
                    edit_project(user)

                elif c == "4":
                    delete_project(user)

                elif c == "5":
                    search_by_date()

                elif c == "6":
                    break

    elif choice == "3":
        activate_account()

    elif choice == "4":
        print("Goodbye 👋")
        break