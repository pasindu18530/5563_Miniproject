import tkinter as tk
from tkinter import messagebox

PAGE_SIZE = 1024  # 1 KB
NUM_PAGES = 8
NUM_FRAMES = 4

# Global page table and next free frame
page_table = [-1] * NUM_PAGES
next_free_frame = 0

def print_page_table_gui():
    table_output = "Current Page Table (Page → Frame):\n"
    for page, frame in enumerate(page_table):
        table_output += f"  Page {page} -> Frame {frame}\n"
    table_output += "-" * 40 + "\n"
    return table_output

def translate(logical_address):
    global next_free_frame

    page_number = logical_address // PAGE_SIZE
    offset = logical_address % PAGE_SIZE

    if page_number >= NUM_PAGES:
        return f"Logical address {logical_address} is INVALID! Page does not exist.\n{'-'*40}"

    # Page fault handling
    if page_table[page_number] == -1:
        if next_free_frame < NUM_FRAMES:
            frame = next_free_frame
            page_table[page_number] = frame
            next_free_frame += 1
            fault_msg = f"PAGE FAULT → Loaded Page {page_number} into Frame {frame}"
        else:
            frame = "N/A"
            fault_msg = "PAGE FAULT → No free frame! (Simulation without replacement)"
    else:
        frame = page_table[page_number]
        fault_msg = "No Page Fault"

    if frame != "N/A":
        physical_address = frame * PAGE_SIZE + offset
    else:
        physical_address = "N/A"

    result = (
        f"Logical Address: {logical_address}\n"
        f"Page Number: {page_number}\n"
        f"Frame Number: {frame}\n"
        f"Offset: {offset}\n"
        f"{fault_msg}\n"
        f"Physical Address: {physical_address}\n"
    )

    return result


# GUI Section

def run_translation():
    user_input = entry_addresses.get().strip()

    if not user_input:
        messagebox.showerror("Error", "Please enter logical addresses!")
        return

    try:
        addresses = [int(a.strip()) for a in user_input.split(",")][:10]
    except ValueError:
        messagebox.showerror("Error", "Invalid input! Use comma-separated integers.")
        return

    output_box.delete("1.0", tk.END)

    for addr in addresses:
        output_box.insert(tk.END, translate(addr) + "\n")
        output_box.insert(tk.END, print_page_table_gui() + "\n")


# GUI Window
root = tk.Tk()
root.title("Virtual Memory Paging Simulator")
root.geometry("700x600")

title_label = tk.Label(root, text="Virtual Memory Paging Simulator (Paging + Page Fault Demo)",
                       font=("Arial", 14, "bold"))
title_label.pack(pady=10)

info_label = tk.Label(root, text=f"Logical Memory: {NUM_PAGES} pages | "
                                 f"Physical Memory: {NUM_FRAMES} frames | "
                                 f"Page Size: {PAGE_SIZE} bytes",
                                 font=("Arial", 10))
info_label.pack()

# Input field
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

lbl = tk.Label(input_frame, text="Enter up to 10 logical addresses (comma-separated):")
lbl.pack(side=tk.LEFT)

entry_addresses = tk.Entry(input_frame, width=40)
entry_addresses.pack(side=tk.LEFT, padx=5)

btn_run = tk.Button(root, text="Translate Addresses", command=run_translation, bg="lightblue")
btn_run.pack(pady=10)

# Output box
output_box = tk.Text(root, width=90, height=25, font=("Courier", 10))
output_box.pack(pady=10)

root.mainloop()
