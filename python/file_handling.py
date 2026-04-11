# open ('filename', 'r') -- open file in read mode
# a.read()

# open('filename','w') -- open file in write mode
# a.write()

# open('filename','a') -- open file in append mode
# a.write()

#  open('filename', "x") -- create new file fail if file present
# a.write()

# v = open(r"D:/dsa-master/python/file_handling.py")
# print(v.read())

# a = open(r"demo.txt", "a")
# a.write("oooooooo")
# a.close()
# print(v.read())

# ----------------------------------------------------------------------------

# CRUD Project using file handling

from pathlib import Path
import os

def readFileandFolder():
    path = Path().cwd()
    items = list(path.rglob('*'))
    for i, item in enumerate(items):
        print(f"{i+1}. {item}")
   

def create():
    try :
        # readFileandFolder()
        name = input("enter file name with extension: ")
        p = Path(name)

        if not p.exists() :
            with open(p, 'w') as fs:
                content = input("what you want to write ")
                fs.write(content)

            print("FILE CREATED SUCCESSFULLY !")
        
        else:
            print("THIS IS ALREDY EXIST !")

    except Exception as e:
        print(f"An error occured as {e}")

def read():
    try :
        name = input("which file you want to read ?")
        p = Path(name)

        if p.exists() and p.is_file():
            with open(p, 'r') as fs:
                content = fs.read()
                print(content)

            print("FILE READED SUCCESSFULLY!")
        else:
            print("File is not present")
    
    except Exception as e:
         print(f"An error occured as {e}")

def update():
    try:
        name = input("which file you want to update")
        p = Path(name)

        if p.exists() and p.is_file():
            print("press 1 for changing file name")
            print("press 2 to overwrite data")
            print("press 3 to append data")

            res = int(input("tell your answer"))

            if res == 1 :
                name2 = input("tell your name")
                p2 =  Path(name2)
                p.rename(p2)

            if res ==2:
                with open(p, 'w') as fs:
                    content = input("Enter data to override : ")
                    fs.write(content)

            if res ==3:
                with open(p, 'a') as fs:
                    content = input("Enter data to append : ")
                    fs.write("" +content)


            print("FILE UPDATED SUCCESSFULLY")
        else:
            print("file not exist")

    except Exception as e:
        print(f'an error occured as {e}')

def delete():
    try:
        name = input("Which file you want to delete ? ")
        p = Path(name)

        if p.exists() and p.is_file():
            os.remove(name)
            print("FILE DELETED SUCCESSFULLY ")

        else :
            print("file not exist")


    except Exception as e :
        print(f"an error occured {e}")


print("press 1 for create file")
print("press 2 for read file")
print("press 3 for update file")
print("press 4 for delete file")


check = int(input("enter your choice: "))

if check == 1:
    create()

if check == 2:
    read()

if check == 3:
    update()

if check == 4:
    delete()

