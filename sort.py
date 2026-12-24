import os
import shutil 


#DOC NOTES
#please utilize this script with the folder structure created in dump.py


#global variables
slates_list = []

datasheet_sort = False
witcam_sort = False
setref_sort = False
hdri_sort = False


#functions

#checks if slate exists
def slate_exists(currentSlate, list_slates):

	slateExists = False

	for x in list_slates:

		if x == currentSlate:
			slateExists = True
			break
		else:
			continue

	return slateExists


#checks if file is .DS store
def DS_store(folder):

	if folder == ".DS_Store":
		return True
	else:
		return False
	
	
#gets slate from folder name
def get_slate(folder):
	slate = ""

	for x in folder:
		if(x != "_"):
			slate += x
		else:
			break

	return slate

def add_slate(slate):
	os.makedirs("sorted/slates/"+ slate)
	slates_list.append(slate)

def add_slate_check(slate, list_slates):
	#creates first slate, adds to slates list
	if not list_slates:
		add_slate(slate)

	else:
	#checks to see if slate exists, adds if not
		if not slate_exists(slate, list_slates):
			add_slate(slate)


def add_witcam_slate_check(slate, list_slates, camera, path):
	if not list_slates:
		add_witcam_slate(slate, list_slates, camera, path)

	else:
		if not slate_exists(slate, list_slates):
			add_witcam_slate(slate,list_slates, camera, path)

def add_witcam_slate(slate,list_slates, camera, path):
	list_slates.append(slate)
	os.mkdir(path + "/" + slate + "_witness_" + camera)

def add_subfolder_check(type_sort):
	if os.path.exists("sorted/slates/" + slate + "/" + type_sort):
		return
	else:
		os.makedirs("sorted/slates/" + slate + "/" + type_sort)


def sort_file_type(path):
	file_list = os.listdir(path)

	os.makedirs(path + "/jpg")
	os.makedirs(path + "/raw")

	for file in file_list:
		if not DS_store(file):

			fileName, fileExt = os.path.splitext(file)
	
			if fileExt == ".jpg" or fileExt == ".jpeg" or fileExt == ".JPG" or fileExt == ".JPEG" :
				shutil.move(path + "/" + file , path + "/jpg")
			
			else:
				shutil.move(path + "/" + file , path + "/raw")
	

def to_sort(sort_type):

	to_sort_obj = os.scandir("to_sort")

	sort_status = False

	for entry in to_sort_obj:

		if not DS_store(entry.name): 

			if entry.name == sort_type:
				sort_status = True

	return sort_status
			


#checks to see if sort has started, creates parent folder if there is none

sorted_folder = False

current = os.scandir('.')

for entry in current: 

	if entry.name == "sorted":

		sorted_folder = True

if sorted_folder == False : 
	os.makedirs("sorted/slates")


#updates slates list in case folder is partially sorted and some slates already exist
if sorted_folder == True:
	slates_check_obj = os.scandir("sorted/slates")

	for entry in slates_check_obj: 
		if not DS_store(entry.name):

			slate = entry.name

			if not slate_exists(slate, slates_list):
				slates_list.append(slate)



#check which folders exist and which folders need sorting

datasheet_sort = to_sort("slates")

#sort datasheets

if datasheet_sort == True: 

	datasheet_path = "to_sort/slates"

	datasheet_obj = os.scandir(datasheet_path)

	for entry in datasheet_obj:

		if not DS_store(entry.name):
			slate = entry.name

			add_slate_check(slate, slates_list)

			add_subfolder_check("wrangler_sheets")


			shutil.move(datasheet_path + "/" + slate + "/" + slate + "_wrangler_sheets", "sorted/slates/" + slate + "/wrangler_sheets" )

	print("Datasheets sorted")	

#sort setref

setref_sort = to_sort("setref")


if setref_sort == True: 

	setref_path = "to_sort/setref"

	setref_obj = os.scandir(setref_path)

	#PUT CHECK HERE TO SEE IF THERE IS ANYTHING IN FOLDER

	for entry in setref_obj:
		if not DS_store(entry.name):
			folder = entry.name

			#find slate token
			slate = ""

			
			slate = get_slate(folder)

			add_slate_check(slate, slates_list)

			add_subfolder_check("setref")

			sort_file_type(setref_path + "/" + folder)

			shutil.move(setref_path + "/" + folder, "sorted/slates/" + slate + "/setref" )

	print("setref sorted")

#sort hdri

hdri_sort = to_sort("hdri")


if hdri_sort == True: 

	hdri_path = "to_sort/hdri"

	hdri_obj = os.scandir(hdri_path)

	#PUT CHECK HERE TO SEE IF THERE IS ANYTHING IN FOLDER

	for entry in hdri_obj:



		if not DS_store(entry.name):
			folder = entry.name

			#find slate token
			slate = ""
		
			slate = get_slate(folder)

			add_slate_check(slate, slates_list)

			add_subfolder_check("hdri")

			sort_file_type(hdri_path + "/" + folder)

			shutil.move(hdri_path + "/" + folder, "sorted/slates/" + slate + "/hdri")

	print("hdri sorted")

# needs to sort into slates folder 
#need to put individual files into folders in structure SLATE_witness_cam

witcam_sort = to_sort("witness")

if witcam_sort == True: 

	witcam_path = "to_sort/witness"

	witcam_cam_obj = os.scandir(witcam_path)


	#pre sort witcam

	for entry in witcam_cam_obj:

		if not DS_store(entry.name):
			camera = entry.name

			witcam_slates_list = []

			witcam_file_obj = os.scandir(witcam_path + "/" + camera)

			path = witcam_path + "/" + camera

			for entry in witcam_file_obj:

				file = entry.name

				slate = ""

				if not DS_store(file):

					slate = get_slate(file)

					add_slate_check(slate, slates_list)

					#checks for duplicates, creates and adds witcam to folders
					add_witcam_slate_check(slate, witcam_slates_list, camera, path)

					add_subfolder_check("witness")
					add_subfolder_check("witness/" + camera)

					new_folder_name = slate + "_witness_" + camera

					shutil.move(path + "/" + file, path + "/" + new_folder_name)

	#sort witcam into slates

	witcam_cam_obj_2 = os.scandir(witcam_path)

	for entry in witcam_cam_obj_2:

		if not DS_store(entry.name):

			camera = entry.name

			witcam_folder_obj = os.scandir(witcam_path + "/" + camera)

			path = witcam_path + "/" + camera

			for entry in witcam_folder_obj:

				folder = entry.name

				slate = get_slate(folder)

				if not DS_store(folder):

					shutil.move(path + "/" + folder, "sorted/slates/" + slate + "/witness/" + camera)

	print("witcam sorted")


