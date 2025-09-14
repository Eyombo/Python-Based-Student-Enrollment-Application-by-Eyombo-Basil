import os
import platform

global listStd #Making ListStd As Super Global Variable
listStd = ["yugesh", "kishor", "gajen", "Gopi"] #List Of Students

def manageStudent(): #Function For The Student Enrollment System

	x = "#" * 30
	y = "=" * 28
	global bye #Making Bye As Super Global Variable
	bye = "\n {}\n# {} #\n# ===> Brought To You By <===  #\n# ===> Basil Jr <===  #\n# {} #\n {}".format(x, y, y, x) # Will Print GoodBye Message

	#Printing Welcome Message And options For This Program
	print(""" 

  ------------------------------------------------------
 |======================================================| 
|======== Welcome To Student Onboarding System	========|
 |======================================================|
  ------------------------------------------------------

Enter 1 : To View Student's List 
Enter 2 : To Add New Student 
Enter 3 : To Search Student 
Enter 4 : To Remove Student 
		
		""")

	try: #Using Exceptions For Validation
		userInput = int(input("Please Select An Above Option: ")) #Will Take Input From User
	except ValueError:
		exit("\nHy! That's Not A Number") #Error Message
	else:
		print("\n") #Print New Line

	#Checking Using Option	
	if(userInput == 1): #This Option Will Print List Of Students
		print("List Students\n")  
		for students in listStd:
			print("=> {}".format(students))

	elif(userInput == 2): #This Option Will Add New Student In The List
		newStd = input("Enter New Student: ")
		if(newStd in listStd): #This Condition Checking The New Student Is Already In List Ur Not
			print("\nThis Student {} Already In The Database".format(newStd))  #Error Message
		else:	
			listStd.append(newStd)
			print("\n=> New Student {} Successfully Add \n".format(newStd))
			for students in listStd:
				print("=> {}".format(students))	

	elif(userInput == 3): #This Option Will Search Student From The List
		srcStd = input("Enter Student Name To Search: ")
		if(srcStd in listStd): #This Condition Searching The Student
			print("\n=> Record Found Of Student {}".format(srcStd))
		else:
			print("\n=> No Record Found Of Student {}".format(srcStd)) #Error Message

	elif(userInput == 4): #This Option Will Remove Student From The List
		rmStd = input("Enter Student Name To Remove: ")
		if(rmStd in listStd): #This Condition Removing The Student From The List 
			listStd.remove(rmStd)
			print("\n=> Student {} Successfully Deleted \n".format(rmStd))
			for students in listStd:
				print("=> {}".format(students))
		else:
			print("\n=> No Record Found of This Student {}".format(rmStd)) #Error Message
	 
	elif(userInput < 1 or userInput > 4): #Validating User Option
		print("Please Enter Valid Option")	#Error Message	
						

manageStudent()

def runAgain(): #Making Runable Problem1353
	runAgn = input("\nwant To Run Again Y/n: ")
	if(runAgn.lower() == 'y'):
		if(platform.system() == "Windows"): #Checking User OS For Clearing The Screen
			print(os.system('cls')) 
		else:
			print(os.system('clear'))
		manageStudent()
		runAgain()
	else:
		quit(bye) #Print GoodBye Message And Exit The Program

runAgain()

import tkinter as tk
from tkinter import messagebox, simpledialog

# Student list
listStd = ["yugesh", "kishor", "gajen", "Gopi"]

# Functions
def view_students():
    if listStd:
        students = "\n".join(listStd)
        messagebox.showinfo("Student List", students)
    else:
        messagebox.showinfo("Student List", "No students enrolled yet.")

def add_student():
    newStd = simpledialog.askstring("Add Student", "Enter new student name:")
    if newStd:
        if newStd in listStd:
            messagebox.showwarning("Duplicate Entry", f"Student '{newStd}' already exists.")
        else:
            listStd.append(newStd)
            messagebox.showinfo("Success", f"Student '{newStd}' successfully added.")

def search_student():
    srcStd = simpledialog.askstring("Search Student", "Enter student name to search:")
    if srcStd:
        if srcStd in listStd:
            messagebox.showinfo("Found", f"Record found: {srcStd}")
        else:
            messagebox.showwarning("Not Found", f"No record found for '{srcStd}'.")

def remove_student():
    rmStd = simpledialog.askstring("Remove Student", "Enter student name to remove:")
    if rmStd:
        if rmStd in listStd:
            listStd.remove(rmStd)
            messagebox.showinfo("Removed", f"Student '{rmStd}' successfully removed.")
        else:
            messagebox.showwarning("Not Found", f"No record found for '{rmStd}'.")

# GUI Setup
root = tk.Tk()
root.title("Student Enrollment System")
root.geometry("400x300")
root.resizable(False, False)

# Header
header = tk.Label(root, text="Student Enrollment System", font=("Arial", 16, "bold"))
header.pack(pady=10)

# Buttons
btn_view = tk.Button(root, text="View Students", width=25, command=view_students)
btn_view.pack(pady=5)

btn_add = tk.Button(root, text="Add Student", width=25, command=add_student)
btn_add.pack(pady=5)

btn_search = tk.Button(root, text="Search Student", width=25, command=search_student)
btn_search.pack(pady=5)

btn_remove = tk.Button(root, text="Remove Student", width=25, command=remove_student)
btn_remove.pack(pady=5)

# Exit button
btn_exit = tk.Button(root, text="Exit", width=25, command=root.quit, fg="red")
btn_exit.pack(pady=20)

root.mainloop()
