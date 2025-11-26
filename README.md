# 5563_Miniproject

Virtual Memory Paging Simulator (Python + Tkinter)

This project is a Virtual Memory Paging Simulator built using Python and Tkinter.
It demonstrates how paging, page tables, logical-to-physical address translation, and page faults work in an operating system.

The simulator allows the user to enter logical addresses and shows,

 Page Number

 Offset

 Frame Number

 Page Faults

 Updated Page Table

 Physical Address

Everything is displayed in a simple GUI window.

 Features

 Paging simulation with page size = 1024 bytes

 Virtual memory with 8 pages

 Physical memory with 4 frames

 Page fault detection and handling

GUI-based output using Tkinter

Allows entering up to 10 logical addresses

Shows updated page table after every translation

Technologies Used

Python 3

Tkinter (built-in UI library)

No external packages required

How to Run

Install Python 3 on your computer.

Download or clone this repository



Navigate to the folder

cd paging-simulator


Run the program

python paging_gui.py


The GUI window will open immediately.

 How It Works

The user enters logical addresses (comma-separated).

The simulator

Calculates page number and offset

Checks if the page is already in memory

If not, triggers a page fault and loads it into the next free frame

If all frames are full, shows “No free frame”

Displays

Translation result

Updated page table


Future Enhancements

Add page replacement algorithms (FIFO, LRU)

Add graphical memory visualization

Add color-coded page faults

Add reset button to clear memory state

