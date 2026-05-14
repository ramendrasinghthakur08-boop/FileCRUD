import streamlit as st
from pathlib import Path
import os

st.set_page_config(page_title="CRUD Operations", layout="centered")

st.title("📁 CRUD Operations System")


# Show files and folders
def list_items():
    p = Path(".")
    return list(p.iterdir())


# Sidebar Menu
menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File",
        "Create Folder",
        "Delete Folder"
    ]
)

# Display current files/folders
st.subheader("Current Files & Folders")

items = list_items()

for item in items:
    st.write(item)


# 1. Create File
if menu == "Create File":

    st.header("Create File")

    file_name = st.text_input("Enter file name")

    content = st.text_area("Enter file content")

    if st.button("Create File"):

        p = Path(file_name)

        if p.exists():
            st.error("File already exists")

        else:
            with open(file_name, "w") as file:
                file.write(content)

            st.success("File Created Successfully")


# 2. Read File
elif menu == "Read File":

    st.header("Read File")

    file_name = st.text_input("Enter file name")

    if st.button("Read File"):

        p = Path(file_name)

        if p.exists() and p.is_file():

            with open(file_name, "r") as file:
                st.text(file.read())

        else:
            st.error("File does not exist")


# 3. Update File
elif menu == "Update File":

    st.header("Update File")

    file_name = st.text_input("Enter file name")

    update_option = st.radio(
        "Select Update Type",
        ["Overwrite", "Append"]
    )

    content = st.text_area("Enter new content")

    if st.button("Update File"):

        p = Path(file_name)

        if p.exists():

            if update_option == "Overwrite":

                with open(file_name, "w") as file:
                    file.write(content)

            else:

                with open(file_name, "a") as file:
                    file.write(content)

            st.success("File Updated Successfully")

        else:
            st.error("File does not exist")


# 4. Delete File
elif menu == "Delete File":

    st.header("Delete File")

    file_name = st.text_input("Enter file name")

    if st.button("Delete File"):

        p = Path(file_name)

        if p.exists() and p.is_file():

            os.remove(p)

            st.success("File Deleted")

        else:
            st.error("File does not exist")


# 5. Rename File
elif menu == "Rename File":

    st.header("Rename File")

    old_name = st.text_input("Enter old file name")

    new_name = st.text_input("Enter new file name")

    if st.button("Rename File"):

        p = Path(old_name)

        if p.exists():

            p.rename(new_name)

            st.success("File Renamed")

        else:
            st.error("File not found")


# 6. Create Folder
elif menu == "Create Folder":

    st.header("Create Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Create Folder"):

        p = Path(folder_name)

        if p.exists():
            st.error("Folder already exists")

        else:
            p.mkdir()

            st.success("Folder Created")


# 7. Delete Folder
elif menu == "Delete Folder":

    st.header("Delete Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Delete Folder"):

        p = Path(folder_name)

        try:

            if p.exists() and p.is_dir():

                p.rmdir()

                st.success("Folder Deleted")

            else:
                st.error("Folder does not exist")

        except:
            st.error("Folder is not empty")