import os

master_folder = "VCF_MASTER"

os.makedirs(master_folder, exist_ok=True)

contact_counter = 0
for folder_num in range(1, 1001):
    folder_path = os.path.join(master_folder, str(folder_num))
    os.makedirs(folder_path, exist_ok=True)
    for file_num in range(1, 1001):
        contact_counter += 1
        first_six = str(contact_counter).zfill(6) 
        number = f"{first_six}3669"

        name = f"Person_{contact_counter}"

        vcard = f"""BEGIN:VCARD
VERSION:3.0
FN:{name}
TEL;TYPE=CELL:{number}
END:VCARD
"""
        file_path = os.path.join(folder_path, f"{file_num}.vcf")
        with open(file_path, "w") as f:
            f.write(vcard)

print(f"{contact_counter} contacts in {master_folder}/ (1000 folders)")
