import encryption
import tkinter as tk
from tkinter import filedialog
import time
 
def open_file_explorer():
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    file_path = filedialog.askopenfilename(parent=root)
    root.destroy()
    if not file_path:
         print('Operation Canceled: No file selected')
         return None
    try:
         with open(file_path, 'r', encoding='utf-8') as file:
              content = file.read()
              print('SUCCESS!!! File opened.')
              return file_path, content
    except Exception as e:
        print(f'ERROR!!! Could NOT read file\nError code: {e}')
        return None

def save(encrypted_text, file_path="encrypted.txt"):
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(encrypted_text)

def prompt_save_path(original_path):
    save_to_original = input(f'Save to original file ({original_path})? (Y/N): ').strip().lower()
    if save_to_original == 'y':
        return original_path
    save_path = input('Enter a path to save the encrypted file (leave blank for "encrypted.txt"): ').strip()
    return save_path or "encrypted.txt"

def choose_cipher_function(action):
    """Prompt for a cipher stage and return the corresponding encryption/decryption function."""
    while True:
        choice = input('Choose cipher stage 1-7 (default 7): ').strip()
        if choice == '':
            choice = '7'
        if choice in [str(i) for i in range(1, 8)]:
            func_name = f"{action}_{choice}"
            cipher_func = getattr(encryption, func_name, None)
            if callable(cipher_func):
                return cipher_func
        print('Invalid choice. Enter a number from 1 to 7.')


def encrypt():
    selected_file = open_file_explorer()
    if selected_file is None:
        return start()
    file_path, content = selected_file
    cipher_func = choose_cipher_function('encrypt')
    encrypted_file = cipher_func(content)
    yes_no = input('Save file? (Y/N):').lower()
    if yes_no == 'y':
        save_path = prompt_save_path(file_path)
        save(encrypted_file, save_path)
    else:
        start()

def decrypt():
    selected_file = open_file_explorer()
    if selected_file is None:
        return start()
    file_path, content = selected_file
    cipher_func = choose_cipher_function('decrypt')
    decrypted_file = cipher_func(content)
    yes_no = input('Save file? (Y/N):').lower()
    if yes_no == 'y':
        save_path = prompt_save_path(file_path)
        save(decrypted_file, save_path)
    else:
        start()

def start():
    encrypt_decrypt = input('Encrypt or Decrypt? (E/D):').lower()
    if encrypt_decrypt == 'e':
        yes_no = input('Encrypt file? (Y/N):').lower()
        if yes_no == 'y':
            encrypt()
        else:
            start()
    elif encrypt_decrypt == "d":
        yes_no = input('Decrypt file? (Y/N):').lower()
        if yes_no == 'y':
            decrypt()
        else:
            start()
    else:
        print('Invalid input!!!\nPlease retry.')
        time.sleep(3)
        start()
            

if __name__ == '__main__':
    start() 