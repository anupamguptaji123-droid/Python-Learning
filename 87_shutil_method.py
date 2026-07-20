import shutil

shutil.copy("87_shutil_method.py", "87_shutil_method2.py")

# shutil.copy2 
# this function is similar to shutil.copy but it is also preserves more metadata about the original file, such as the timestamp

# shutil.copytree
# shutil.copytree() is a function in Python's shutil module that is used to copy an entire directory (folder) along with all its files and subdirectories to a new location.

# shutil.move
# shutil.move() is a function in Python's shutil module that is used to move a file or an entire directory (folder) from one location to another. It can also rename a file or folder if the destination specifies a new name.

# import shutil

# shutil.move(src, dst)

# src → Source file or folder to move.
# dst → Destination path or new name.


# shutil.rmtree
# shutil.rmtree() is a function in Python's shutil module that is used to delete an entire directory (folder) and all of its contents, including subfolders and files.

# ⚠️ Be careful: Once deleted, the folder and its contents cannot be recovered easily.

# Syntax
# import shutil

# shutil.rmtree(path)
# Parameter

# path → The directory you want to delete. (it means folder)

# os.remove("filename")  #it means it will delete file

# with the help of shutil method we cannot delete our file that why we use  os.remove to delete  a file