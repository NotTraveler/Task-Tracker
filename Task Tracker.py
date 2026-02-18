import json
import datetime

FILE_PATH = r"M:\roadsh project\Task Tracker\Task.json"

def save_tasks(Tasks):
    try:
        with open(FILE_PATH,'w') as f:
            json.dump(Tasks, f, indent=4)
    
    except FileNotFoundError:
        print("file not found")

class Get():
    def Get_Task(self):
        #to get details
        Description = input("Enter the description of the Task: ")
        Status = input("Choose the status:(in-progress or todo): ")
        Date = datetime.date.today().isoformat()
        Day = datetime.date.today().strftime("%a")
        try:       
            with open(FILE_PATH, "r+") as File: #open the Task.json as File
                try:
                    Tasks = json.load(File) #To get the contents in file
                except json.JSONDecodeError: # to handle the wrong foramate or currupted json file
                    print("File is empty or corrupted. Resetting it.")
                    Tasks = []

                if Tasks: #to generate the new id for the task  
                    new_id = max(task["id"] for task in Tasks) + 1 #it will loop through the tasks in the file and gets the max id
            
                else:
                    new_id = 1 #if there is no id it will generate a new id as 1
                
                Task = {"id":new_id,"Description":Description,"Status":Status,"Date":Date,"Day":Day} #this is to create a task in the dictionary formate
            
                Tasks.append(Task) #the new task is appended to the Tasks varible(which has the contents of the file) as list of dictionaries

                save_tasks(Tasks)
                   
        except FileNotFoundError: #to handle file not found
            print("cant find the file, creating new file")
            with open(FILE_PATH, "w") as File: #creating a new file if file is not found
                Task = {"id": 1,"Description": Description,"Status": Status,"Date": Date,"Day": Day}
                json.dump([Task], File, indent=4)

class Update():
    def Update_Task(self):
        uid = int(input("Enter the id of the task to be updated: ")) #to get the id of the task that need to be modified
       
        while True:
            What_to_upd = (input("What you wanna update \ndescription? \nstatus")).capitalize().strip()#to get what need to be modified in that task
           
            if What_to_upd in ["Description","Status"]:
                break
           
            else:
                print("enter description or status")
        try:
            with open(FILE_PATH, "r+") as File: #opens the Task.json file
                try:
                    Tasks = json.load(File) #convert the json object to python object and save it in Tasks
                except json.JSONDecodeError: # to handle the wrong foramate or currupted json file
                    print("File corrupted. Resetting.")
                    Tasks = []

                Upd_Task = next((task for task in Tasks if task["id"] == uid),None) #to get the specific task with has has the same id as uid
            
                print(Upd_Task)
                if Upd_Task != None:
                    if What_to_upd == "Description":
                        new_desc = input("Enter the new description: ") #to get the new description
                        Upd_Task["Description"] = new_desc #update it to the old one
                    
                    elif What_to_upd == "Status":
                        new_Sta = input("Enter the new status: ") #to get the new status
                        Upd_Task["Status"] = new_Sta #update it to the old one
                    save_tasks(Tasks) #calling the save function
                else:
                    print(f"there is no task with the same id as {uid}")
        except FileNotFoundError:
            print("The file is not found.")

class Show():
    def Show_Task(self,uid):
        try:
            with open(FILE_PATH, "r") as File: #to open the file
                    try:
                        Tasks = json.load(File) #convert the json object to python object and save it in Tasks
                    except json.JSONDecodeError: # to handle the wrong foramate or currupted json file
                        print("File corrupted. Resetting.")
                        Tasks = []
                    if uid == None: #to print all the tasks, if uid is none
                        for Task in Tasks:
                            print(f"Description: {Task['Description']}\n Status: {Task['Status']}\n started Date: {Task['Date']}")
                    
                    else: #to print a specific task
                        Task = next((Task for Task in Tasks if Task["id"]==uid),None) #to get the specific task
                        if Task != None:   
                            print(f"Description: {Task['Description']}\n Status: {Task['Status']}\n started Date: {Task['Date']}")
                        else:
                            print("there is no task with that id")
        except FileNotFoundError:
            print("file not found")

class Delete():
    def Delete_Task(self,uid):
        try:
            with open(FILE_PATH, "r+") as File: #to open the file
                try:
                    Tasks = json.load(File) #convert the json object to python object and save it in Tasks
                except json.JSONDecodeError: # to handle the wrong foramate or currupted json file
                    print("File corrupted. Resetting.")
                    Tasks = []
                Tasks = [Task for Task in Tasks if Task["id"] != uid] #to get tasks that dont have the same id as uid
                
                save_tasks(Tasks) #calling the save funtion
        except FileNotFoundError:
            print("File is not found.")

def main():
    while True:
        try:
            user_input = int(input("1.add task \n2.update task \n3.show task \n4.delete task \n5.exit \n>enter your choice: "))
        except ValueError: #to handle input that cant be converted into int
            print("enter a vaild number")
            continue #to continue the program without ending it
        
        if user_input == 1:
            Get().Get_Task()
        
        elif user_input ==2:
            Update().Update_Task()
        
        elif user_input == 3:
                to_show = input("Enter the id of the task or type 'all' for everything: ")
                if to_show.lower() == "all": #to check if the input is all or not
                    Show().Show_Task(None)
                elif to_show.isdigit(): #to check the given input is a digit or not
                    Show().Show_Task(int(to_show))
                else:
                    print("Enter a valid digit or all.")
        
        elif user_input == 4:
            try:
                dele = int(input("Enter the uid of the task to be deleted: "))
            except ValueError: #to handle input that cant be converted into int 
                print("enter valid number.")
                return
            Delete().Delete_Task(dele)
        
        elif user_input == 5:
            break
        
        else:
            print("Enter the available input")

if __name__ == "__main__":
    main()