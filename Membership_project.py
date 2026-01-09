import os
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


class Member:
    def __init__(self, first_name, last_name, membership_id, membership_status='inactive'):
        self.first_name = first_name
        self.last_name = last_name
        self.membership_id = membership_id
        self.membership_status = membership_status

    
    def display_members(self):
        print (f"First Name: {self.first_name}")
        print (f"Last Name: {self.last_name}")
        print (f"Membership ID: {self.membership_id}")
        print (f"Memership Status: {self.membership_status}")
        print ("_" *20)

def serching_members(members):
    found_members = []
    print ("\nSearching By\n")
    print ("Choose an action\n")
    print ("1. Serach by ID number\n")
    print ("2. searching by first name\n")
    print ("3. searching by status")

    searching_choice = input ("Enter Your Choice: ")

    if searching_choice == '1':
        clear_screen()
        searching_id = input ("Enter the Membership ID: ")
        for x in members:
            if x.membership_id == searching_id:
                found_members.append(x)
                break

    elif searching_choice == '2':
        clear_screen()
        searching_name = input ("Enter Membership First Name: ")
        for x in members:
            if x.first_name.lower() == searching_name.lower():
                found_members.append(x)

    elif searching_choice == '3':
        clear_screen()
        searching_status = input ("Enter The Membership Status (Active - Inactive ): ")
        for x in members:
            if x.membership_status.lower() == searching_status.lower():
                found_members.append(x)
    
    if found_members:
        for x in found_members:
            print ("Found Members")
            x.display_members()
        time.sleep(5)
    else:
        print ("Sorry, Members no found")


def creat_member():
    first_name = input ("Enter The First Name: ")
    last_name = input ("Enter The Last Name: ")
    membership_id = input ("Enter Membership ID: ")
    membership_status = input ("Enter Membership Status Or Click Enter To skip: ")

    if not membership_status:
        membership_status = "inactive"
    
    return Member(first_name, last_name, membership_id, membership_status)

members = []
while True:
    print ("Welcome to Gym Mangement \n")
    print ("Chosse an action\n")
    print ("1. Add new member")
    print ("2. Display All Members")
    print ("3. Searching Members")
    print ("4. Exit...")

    choice = input ("Enter Your Choice: ")

    if choice == '1':
        clear_screen()
        members.append(creat_member())
        print ("User Adedd Successfully!")
        time.sleep(2)
    
    elif choice == '2':
        clear_screen()
        if members:
            print ("Displaying All users")
            for x in members:
                x.display_members()
        else:
            print ("There is no Members To display")
    
    elif choice == '3':
        serching_members(members)
    
    elif choice == '4':
        print ("Exiting....")
        break

    else:
        print ("Invalid Choice Please Try again....")

