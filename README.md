# TF_VFX_Data_Sort

Expanded data sorting tool for VFX On-Set Pipelines, generating show specific deliverable

Running dump.py generates base folder structure for card dumps prior to presort. This is the folder structure required to smoothly run sort.py.

A presort is then conducted, with each folder needing to be manually renamed based on the scene slate. It is these names that sort.py uses to create and sort into the deliverable format. This reduces the data sorting process to the slate identification of each folder, with this tool undertaking the arduous process of moving each individual file into it's slate based folder structure and manually separating jpg and raw files. Running sort.py takes presorted data and organizes it into deliverable format.
