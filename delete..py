import os

fileName="student-details.csv"
if not os.path.exists(fileName):
    os.remove(fileName)
    print("The file has been deleted successfully.")
else:
    print("The file does not exist.")
