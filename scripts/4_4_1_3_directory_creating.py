import os


os.mkdir(
    "my_first_directory"
)  # relative path which will create the directory in the current directory
os.mkdir("./my_first_directory")  # it has the same effect as the path above
os.mkdir(
    "../my_first_directory"
)  # relative path which will create the directory in the parent directory
os.mkdir(
    "D:/Dane/opalapi/data/python/courses/python_essentials_2/my_first_directory"
)  # absolute path
os.makedirs("my_first_directory/my_second_directory")  # creating nested directory
print(
    os.listdir()
)  # returns a list of files and directories in the path passed as an argument
print(os.listdir("."))  # it has the same effect as the path above
print(os.listdir(".."))  # the same effect on parent directory
os.chdir(
    "my_first_directory"
)  # changes the current working directory to the specified path
print(os.listdir())
os.chdir("..")
print(os.listdir())
# for dirctry in os.listdir():
#     print(dirctry)
