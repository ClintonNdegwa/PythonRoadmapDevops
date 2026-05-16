############################################################
# Activity 1 File Renamer
############################################################
""" Goal of the activity:
Build a script that renames files in a selected folder using a simple pattern.
Example: report.txt → CLIENT_report.txt or file1.dll → BUILD_001_file1.dll etc.
"""

import os

print(os.getcwd()) #getting my current working directory
os.chdir('RandomDir/Folder1') #learnt how to switch to another directory

targetfolder = os.getcwd() #this should be the new directory I switched to 'RandomDir/Folder1'

#looping through my directory
for item in os.listdir(targetfolder):
#     #giving the condition that i want to target a file using the isfile function
    if os.path.isfile(os.path.join(targetfolder,item)):
        #doing the renaming bit
        #adding a condition to filter renamed files, so that i dont end up with 'Renamed fileRenamed file' and so on
        if 'Renamed file' not in item: #this condition will check if the file has already been renamed, if it has then it will skip the renaming process
            #this is important because if i run the code again without this condition, it will keep adding 'Renamed file' to the file name, which is not what i want
            #an alternative to this would be to have a completely different name for the renamed files, but for now i will just add a suffix to the original file names
            os.rename(
                #first argument
                os.path.join(targetfolder, item), 
                #2nd argument, how my files will be renamed
                os.path.join(targetfolder, 'Renamed file' + item)
            )
            print(os.listdir(targetfolder))
        else: 
            print('file seemed to have been named already!') #get the error when the file is already renamed

# The above code will add a prefix to the original file names
# next step i will try to have all files renamed completely different, (tho' at this point i think i have achieved the goal)
