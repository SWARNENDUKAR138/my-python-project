#import os

#command = "uptime"
#command = "date"


#def check_cpu(command):   # Defining a Function
#    print(os.system(command))

#def check_date(command):  # Defining a function
 #   print(os.system(command))

#def check_ram(command):
 #   print(os.system(command))

#def check_uptime(command):
 #   print(os.system(command))

#check_uptime("uptime")  # calling a function 


import os

def run_command(command): #defining a function
    return os.system(command)
#run_command("date") # calling a function
run_command("df -h") # calling a function  


import datetime
def show_date():
    return datetime.datetime.today()
today=show_date()
print(today)