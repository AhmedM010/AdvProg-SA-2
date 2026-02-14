from tkinter import *
from tkinter import messagebox

# Global variable
students = []

def load_students():
    # Load student data from file
    global students
    try:
        with open("studentMarks.txt", "r") as file:
            lines = file.readlines()
            # Skip first line (student count) and process student data
            for line in lines[1:]:
                data = line.strip().split(',')
                if len(data) >= 6:
                    student_id = data[0].strip()
                    name = data[1].strip()
                    course_marks = [int(data[2].strip()), int(data[3].strip()), int(data[4].strip())]
                    exam_mark = int(data[5].strip())
                    
                    students.append({
                        'id': student_id,
                        'name': name,
                        'course_marks': course_marks,
                        'exam_mark': exam_mark
                    })
    except FileNotFoundError:
        messagebox.showerror("Error", "studentMarks.txt file not found!")

def calculate_performance(student):
    # Calculate total marks, percentage and grade for a student
    total_coursework = sum(student['course_marks'])
    total_marks = total_coursework + student['exam_mark']
    percentage = (total_marks / 160) * 100
    percentage = round(percentage, 1)
    
    if percentage >= 70: grade = 'A'
    elif percentage >= 60: grade = 'B'
    elif percentage >= 50: grade = 'C'
    elif percentage >= 40: grade = 'D'
    else: grade = 'F'
    
    return total_coursework, total_marks, percentage, grade

def view_all_students():
    # Display all student records
    clear_display()
    
    if not students:
        update_display("No student data loaded!")
        return
    
    # Header
    header = f"{'Name':<20} {'ID':<8} {'Coursework':<12} {'Exam':<6} {'Total':<6} {'%':<6} {'Grade'}\n"
    header += "-" * 70
    display_text_content = header + "\n"
    
    total_percentage = 0
    
    # Student records
    for student in students:
        total_coursework, total_marks, percentage, grade = calculate_performance(student)
        display_text_content += f"{student['name']:<20} {student['id']:<8} {total_coursework:<12} {student['exam_mark']:<6} {total_marks:<6} {percentage:<6} {grade}\n"
        total_percentage += percentage
    
    # Summary
    avg_percentage = total_percentage / len(students)
    display_text_content += f"\nSummary: {len(students)} students, Average: {avg_percentage:.1f}%"
    
    update_display(display_text_content)
    
def view_individual():
    # View individual student record
    clear_display()
    
    if not students:
        update_display("No student data loaded!")
        return
    
    # Create selection menu
    menu_text = "Select a student:\n" + "-" * 30 + "\n"
    for i, student in enumerate(students, 1):
        menu_text += f"{i}. {student['name']} ({student['id']})\n"
    
    update_display(menu_text)
    
    # Entry for selection
    select_frame = Frame(display_frame, bg="#16161d")
    select_frame.grid(row=1, column=0, columnspan=2, pady=10, sticky="ew")
    
    select_frame.grid_columnconfigure(0, weight=0)
    select_frame.grid_columnconfigure(1, weight=0)
    select_frame.grid_columnconfigure(2, weight=0)
    select_frame.grid_columnconfigure(3, weight=1)

    Label(select_frame, text="Enter student number (1-" + str(len(students)) + "):", 
            fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10)).grid(row=0, column=0, padx=5)

    select_entry = Entry(select_frame, width=5, font=("fixedsys", 10), 
                        bg="#16161d", fg="#d3d3d3", insertbackground="#d3d3d3")
    select_entry.grid(row=0, column=1, padx=5)
    
    def show_selected():
        try:
            selection = int(select_entry.get()) - 1
            if 0 <= selection < len(students):
                student = students[selection]
                total_coursework, total_marks, percentage, grade = calculate_performance(student)
                
                result = f"Student Record:\n" + "="*40 + f"""
Name: {student['name']}
ID: {student['id']}
Coursework Marks: {student['course_marks']} (Total: {total_coursework})
Exam Mark: {student['exam_mark']}
Total Marks: {total_marks}/160
Percentage: {percentage}%
Grade: {grade}"""

                clear_display()
                update_display(result)
            else:
                messagebox.showerror("Error", "Invalid selection!")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")
    
    view_button = Button(select_frame, text="View", command=show_selected,
            fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10))
    view_button.grid(row=0, column=2, padx=5)

def show_highest():
    # Show student with highest overall mark
    clear_display()
    
    if not students:
        update_display("No student data loaded!")
        return
    
    highest_student = None
    highest_total = -1
    
    for student in students:
        _, total_marks, _, _ = calculate_performance(student)
        if total_marks > highest_total:
            highest_total = total_marks
            highest_student = student
    
    if highest_student:
        total_coursework, total_marks, percentage, grade = calculate_performance(highest_student)
        result = f"HIGHEST SCORING STUDENT\n" + "="*40 + f"""
Name: {highest_student['name']}
ID: {highest_student['id']}
Coursework: {total_coursework}/60
Exam: {highest_student['exam_mark']}/100
Total: {total_marks}/160
Percentage: {percentage}%
Grade: {grade}"""
        
        update_display(result)

def show_lowest():
    # Show student with lowest overall mark
    clear_display()
    
    if not students:
        update_display("No student data loaded!")
        return
    
    lowest_student = None
    lowest_total = 999
    
    for student in students:
        _, total_marks, _, _ = calculate_performance(student)
        if total_marks < lowest_total:
            lowest_total = total_marks
            lowest_student = student
    
    if lowest_student:
        total_coursework, total_marks, percentage, grade = calculate_performance(lowest_student)
        result = f"LOWEST SCORING STUDENT\n" + "="*40 + f"""
Name: {lowest_student['name']}
ID: {lowest_student['id']}
Coursework: {total_coursework}/60
Exam: {lowest_student['exam_mark']}/100
Total: {total_marks}/160
Percentage: {percentage}%
Grade: {grade}"""
        
        update_display(result)
        
def sort_students():
    # Sort student records by various criteria
    clear_display()
    
    if not students:
        update_display("No student data loaded!")
        return
    
    # Create sort selection menu
    menu_text = "Sort Students By:\n" + "=" * 30 + "\n"
    menu_text += "1. Name (A-Z)\n"
    menu_text += "2. Name (Z-A)\n"
    menu_text += "3. Total Score (High-Low)\n"
    menu_text += "4. Total Score (Low-High)\n"
    menu_text += "5. Student ID\n"
    
    update_display(menu_text)
    
    # Entry for selection
    select_frame = Frame(display_frame, bg="#16161d")
    select_frame.grid(row=1, column=0, columnspan=2, pady=10, sticky="ew")
    
    select_frame.grid_columnconfigure(0, weight=0)
    select_frame.grid_columnconfigure(1, weight=0)
    select_frame.grid_columnconfigure(2, weight=0)
    select_frame.grid_columnconfigure(3, weight=1)
    
    show_sort_options = Label(select_frame, text="Enter sort option (1-5):", 
          fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10))
    show_sort_options.grid(row=0, column=0, padx=5)
    
    select_entry = Entry(select_frame, width=5, font=("fixedsys", 10), 
                        bg="#16161d", fg="#d3d3d3", insertbackground="#d3d3d3")
    select_entry.grid(row=0, column=1, padx=5)
    
    def perform_sort():
        try:
            option = int(select_entry.get())
            sorted_students = students.copy()
            
            if option == 1:  # Name A-Z
                sorted_students.sort(key=lambda x: x['name'])
                sort_type = "Name (A-Z)"
            elif option == 2:  # Name Z-A
                sorted_students.sort(key=lambda x: x['name'], reverse=True)
                sort_type = "Name (Z-A)"
            elif option == 3:  # Total High-Low
                sorted_students.sort(key=lambda x: sum(x['course_marks']) + x['exam_mark'], reverse=True)
                sort_type = "Total Score (High-Low)"
            elif option == 4:  # Total Low-High
                sorted_students.sort(key=lambda x: sum(x['course_marks']) + x['exam_mark'])
                sort_type = "Total Score (Low-High)"
            elif option == 5:  # Student ID
                sorted_students.sort(key=lambda x: x['id'])
                sort_type = "Student ID"
            else:
                messagebox.showerror("Error", "Invalid option!")
                return
            
            # Display sorted results
            header = f"SORTED BY: {sort_type}\n"
            header += f"{'Name':<20} {'ID':<8} {'Coursework':<12} {'Exam':<6} {'Total':<6} {'%':<6} {'Grade'}\n"
            header += "-" * 70
            display_text_content = header + "\n"
            
            total_percentage = 0
            for student in sorted_students:
                total_coursework, total_marks, percentage, grade = calculate_performance(student)
                display_text_content += f"{student['name']:<20} {student['id']:<8} {total_coursework:<12} {student['exam_mark']:<6} {total_marks:<6} {percentage:<6} {grade}\n"
                total_percentage += percentage
            
            avg_percentage = total_percentage / len(sorted_students)
            display_text_content += f"\nSummary: {len(sorted_students)} students, Average: {avg_percentage:.1f}%"
            
            clear_display()
            update_display(display_text_content)
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")
    
    sort_button = Button(select_frame, text="Sort", command=perform_sort,
          fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10))
    sort_button.grid(row=0, column=2, padx=5)

def add_student():
    # Add a new student record
    clear_display()
    
    # Create input form
    form_text = "ADD NEW STUDENT\n" + "=" * 30 + "\n"
    form_text += "Enter student details:\n"
    update_display(form_text)
    
    # Input frame
    input_frame = Frame(display_frame, bg="#16161d")
    input_frame.grid(row=1, column=0, columnspan=2, pady=10, sticky="n")
    
    # Input fields
    fields = [
        ("Student ID:", "id_entry"),
        ("Full Name:", "name_entry"), 
        ("Course Mark 1:", "course1_entry"),
        ("Course Mark 2:", "course2_entry"),
        ("Course Mark 3:", "course3_entry"),
        ("Exam Mark:", "exam_entry")
    ]
    
    entries = {}
    for i, (label_text, entry_name) in enumerate(fields):
        Label(input_frame, text=label_text, fg="#d3d3d3", bg="#16161d", 
              font=("fixedsys", 10)).grid(row=i, column=0, sticky="w", pady=2, padx=5)
        entry = Entry(input_frame, width=20, font=("fixedsys", 10), 
                     bg="#16161d", fg="#d3d3d3", insertbackground="#d3d3d3")
        entry.grid(row=i, column=1, padx=5, pady=2)
        entries[entry_name] = entry
    
    def save_student():
        try:
            # Validate and get input values
            student_id = entries['id_entry'].get().strip()
            name = entries['name_entry'].get().strip()
            course1 = int(entries['course1_entry'].get())
            course2 = int(entries['course2_entry'].get())
            course3 = int(entries['course3_entry'].get())
            exam = int(entries['exam_entry'].get())
            
            # Validate ranges
            if not (1000 <= int(student_id) <= 9999):
                messagebox.showerror("Error", "Student ID must be between 1000-9999")
                return
            if not all(0 <= mark <= 20 for mark in [course1, course2, course3]):
                messagebox.showerror("Error", "Course marks must be 0-20")
                return
            if not (0 <= exam <= 100):
                messagebox.showerror("Error", "Exam mark must be 0-100")
                return
            
            # Add to students list
            new_student = {
                'id': student_id,
                'name': name,
                'course_marks': [course1, course2, course3],
                'exam_mark': exam
            }
            students.append(new_student)
            
            # Save to file
            save_to_file()
            
            messagebox.showinfo("Success", f"Student {name} added successfully!")
            view_all_students()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for marks!")
    
    Button(input_frame, text="Save Student", command=save_student,
           fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10)).grid(row=len(fields), column=0, columnspan=2, pady=10)

def delete_student():
    # Delete a student record
    clear_display()
    
    if not students:
        update_display("No student data loaded!")
        return
    
    # Create selection menu
    menu_text = "DELETE STUDENT\n" + "=" * 30 + "\n"
    for i, student in enumerate(students, 1):
        menu_text += f"{i}. {student['name']} ({student['id']})\n"
    
    update_display(menu_text)
    
    # Entry for selection
    select_frame = Frame(display_frame, bg="#16161d")
    select_frame.grid(row=1, column=0, columnspan=2, pady=10, sticky="ew")
    
    select_frame.grid_columnconfigure(0, weight=0)
    select_frame.grid_columnconfigure(1, weight=0)
    select_frame.grid_columnconfigure(2, weight=0)
    select_frame.grid_columnconfigure(3, weight=1)
    
    Label(select_frame, text="Enter student number to delete (1-" + str(len(students)) + "):", 
          fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10)).grid(row=0, column=0, padx=5)
    
    select_entry = Entry(select_frame, width=5, font=("fixedsys", 10), 
                        bg="#16161d", fg="#d3d3d3", insertbackground="#d3d3d3")
    select_entry.grid(row=0, column=1, padx=5)
    
    def delete_selected():
        try:
            selection = int(select_entry.get()) - 1
            if 0 <= selection < len(students):
                student = students[selection]
                
                # Confirm deletion
                if messagebox.askyesno("Confirm", f"Delete {student['name']} ({student['id']})?"):
                    deleted_student = students.pop(selection)
                    save_to_file()
                    messagebox.showinfo("Success", f"Student {deleted_student['name']} deleted!")
                    view_all_students()
            else:
                messagebox.showerror("Error", "Invalid selection!")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")
    
    Button(select_frame, text="Delete", command=delete_selected,
           fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10)).grid(row=0, column=2, padx=5)

def update_student():
    # Update a student record
    clear_display()
    
    if not students:
        update_display("No student data loaded!")
        return
    
    # Create selection menu
    menu_text = "UPDATE STUDENT\n" + "=" * 30 + "\n"
    for i, student in enumerate(students, 1):
        menu_text += f"{i}. {student['name']} ({student['id']})\n"
    
    update_display(menu_text)
    
    # Entry for selection
    select_frame = Frame(display_frame, bg="#16161d")
    select_frame.grid(row=1, column=0, columnspan=2, pady=10, sticky="ew")
    
    select_frame.grid_columnconfigure(0, weight=0)
    select_frame.grid_columnconfigure(1, weight=0)
    select_frame.grid_columnconfigure(2, weight=0)
    select_frame.grid_columnconfigure(3, weight=1)
    
    Label(select_frame, text="Enter student number to update (1-" + str(len(students)) + "):", 
          fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10)).grid(row=0, column=0, padx=5)
    
    select_entry = Entry(select_frame, width=5, font=("fixedsys", 10), 
                        bg="#16161d", fg="#d3d3d3", insertbackground="#d3d3d3")
    select_entry.grid(row=0, column=1, padx=5)
    
    def show_update_options():
        try:
            selection = int(select_entry.get()) - 1
            if 0 <= selection < len(students):
                student = students[selection]
                show_update_form(student, selection)
            else:
                messagebox.showerror("Error", "Invalid selection!")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")
    
    Button(select_frame, text="Select", command=show_update_options,
           fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10)).grid(row=0, column=2, padx=5)

def show_update_form(student, index):
    # Show form to update student details
    clear_display()
    
    form_text = f"UPDATE STUDENT: {student['name']}\n" + "=" * 40 + "\n"
    form_text += "Update fields (leave blank to keep current):\n"
    update_display(form_text)
    
    # Input frame
    input_frame = Frame(display_frame, bg="#16161d")
    input_frame.grid(row=1, column=0, columnspan=2, pady=10, sticky="n")
    
    # Input fields with current values
    fields = [
        ("Full Name:", "name_entry", student['name']),
        ("Course Mark 1:", "course1_entry", str(student['course_marks'][0])),
        ("Course Mark 2:", "course2_entry", str(student['course_marks'][1])),
        ("Course Mark 3:", "course3_entry", str(student['course_marks'][2])),
        ("Exam Mark:", "exam_entry", str(student['exam_mark']))
    ]
    
    entries = {}
    for i, (label_text, entry_name, current_value) in enumerate(fields):
        Label(input_frame, text=label_text, fg="#d3d3d3", bg="#16161d", 
              font=("fixedsys", 10)).grid(row=i, column=0, sticky="w", pady=2, padx=5)
        entry = Entry(input_frame, width=20, font=("fixedsys", 10), 
                     bg="#16161d", fg="#d3d3d3", insertbackground="#d3d3d3")
        entry.insert(0, current_value)
        entry.grid(row=i, column=1, padx=5, pady=2)
        entries[entry_name] = entry
    
    def save_updates():
        try:
            # Update fields if provided
            name = entries['name_entry'].get().strip()
            if name:
                students[index]['name'] = name
            
            # Update course marks if provided
            course_marks = students[index]['course_marks'].copy()
            for i, entry_name in enumerate(['course1_entry', 'course2_entry', 'course3_entry']):
                value = entries[entry_name].get().strip()
                if value:
                    course_marks[i] = int(value)
                    if not (0 <= course_marks[i] <= 20):
                        messagebox.showerror("Error", "Course marks must be 0-20")
                        return
            students[index]['course_marks'] = course_marks
            
            # Update exam mark if provided
            exam = entries['exam_entry'].get().strip()
            if exam:
                students[index]['exam_mark'] = int(exam)
                if not (0 <= students[index]['exam_mark'] <= 100):
                    messagebox.showerror("Error", "Exam mark must be 0-100")
                    return
            
            # Save to file
            save_to_file()
            
            messagebox.showinfo("Success", f"Student {students[index]['name']} updated successfully!")
            view_all_students()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for marks!")
    
    Button(input_frame, text="Save Updates", command=save_updates,
           fg="#d3d3d3", bg="#16161d", font=("fixedsys", 10)).grid(row=len(fields), column=0, columnspan=2, pady=10)

def save_to_file():
    #Save students data back to file
    try:
        with open("studentMarks.txt", "w") as file:
            # Write student count
            file.write(f"{len(students)}\n")
            # Write student records
            for student in students:
                course_marks = student['course_marks']
                file.write(f"{student['id']}, {student['name']}, {course_marks[0]}, {course_marks[1]}, {course_marks[2]}, {student['exam_mark']}\n")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save file: {e}")

def clear_display():
    # Clear the display area
    for widget in display_frame.winfo_children():
        widget.destroy()
    
    # Recreate the display text and scrollbar using grid
    display_frame.grid_rowconfigure(0, weight=1)
    display_frame.grid_rowconfigure(1, weight=0)
    display_frame.grid_columnconfigure(0, weight=1)
    display_frame.grid_columnconfigure(1, weight=0)
    
    global display_text, scrollbar
    display_text = Text(display_frame, wrap=WORD, width=80, height=15,
                       font=("fixedsys", 10), fg="#d3d3d3", bg="#16161d",
                       insertbackground="#d3d3d3", state=DISABLED)
    scrollbar = Scrollbar(display_frame, command=display_text.yview)
    display_text.configure(yscrollcommand=scrollbar.set)
    
    display_text.grid(row=0, column=0, sticky="nsew", padx=(10, 0), pady=5)
    scrollbar.grid(row=0, column=1, sticky="ns", pady=5)
    
    update_display("Select an option from the menu above")

def update_display(content):
    # Helper function to update display text
    display_text.config(state=NORMAL)
    display_text.delete(1.0, END)
    display_text.insert(END, content)
    display_text.config(state=DISABLED)

# Create main window
root = Tk()
root.title("Student Manager")
root.configure(bg="#16161d")

# Configure main container grid
main_frame = Frame(root, bg="#16161d")
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

main_frame.grid_rowconfigure(0, weight=0)  # Title
main_frame.grid_rowconfigure(1, weight=0)  # Menu frame
main_frame.grid_rowconfigure(2, weight=1)  # Display area
main_frame.grid_columnconfigure(0, weight=1)

# Title - row 0
title_label = Label(main_frame, font=("fixedsys", 20, "normal"),
                    text="Student Manager",
                    fg="#d3d3d3", bg="#16161d")
title_label.grid(row=0, column=0, pady=10)

# Menu frame with highlight border - row 1
menu_frame = Frame(main_frame, highlightthickness=3, 
                     highlightbackground="#d3d3d3", bg="#16161d")
menu_frame.grid(row=1, column=0, sticky="ew", pady=10)
menu_frame.grid_columnconfigure(0, weight=1)
menu_frame.grid_columnconfigure(3, weight=1)

# Menu buttons
button_style = {
    'font': ("fixedsys", 12, "normal"),
    'fg': "#d3d3d3", 
    'bg': "#16161d",
    'width': 25,
    'height': 2,
    'pady': 5,
    'padx': 10
}

all_student_button = Button(menu_frame, text="1. View All Student \n Records", 
                            command=view_all_students, **button_style)
all_student_button.grid(row=0, column=1, padx=5, pady=5)
individual_button = Button(menu_frame, text="2. View Individual \n Student Record", 
                          command=view_individual, **button_style)
individual_button.grid(row=1, column=1, padx=5, pady=5)
highest_button = Button(menu_frame, text="3. Highest Score", 
                       command=show_highest, **button_style)
highest_button.grid(row=2, column=1, padx=5, pady=5)
lowest_button = Button(menu_frame, text="4. Lowest Score", 
                      command=show_lowest, **button_style)
lowest_button.grid(row=3, column=1, padx=5, pady=5)
sort_students_button = Button(menu_frame, text="5. Sort Students", 
                            command=sort_students, **button_style)
sort_students_button.grid(row=0, column=2, padx=5, pady=5)
add_student_button = Button(menu_frame, text="6. Add Student", 
                          command=add_student, **button_style)
add_student_button.grid(row=1, column=2, padx=5, pady=5)
remove_student_button = Button(menu_frame, text="7. Remove Student", 
                       command=delete_student, **button_style)
remove_student_button.grid(row=2, column=2, padx=5, pady=5)
update_student_button = Button(menu_frame, text="8. Update Student", 
                      command=update_student, **button_style)
update_student_button.grid(row=3, column=2, padx=5, pady=5)

# Display area with highlight border
display_frame = Frame(main_frame, highlightthickness=3, 
                        highlightbackground="#d3d3d3", bg="#16161d")
display_frame.grid(row=2, column=0, sticky="nsew", pady=10)

# Configure display_frame grid
display_frame.grid_rowconfigure(0, weight=1)  # Text area expands
display_frame.grid_rowconfigure(1, weight=0)  # Controls fixed height
display_frame.grid_columnconfigure(0, weight=1)  # Main content
display_frame.grid_columnconfigure(1, weight=0)  # Scrollbar

# Initialize display
clear_display()

# Load data on startup
load_students()

# Start application
root.mainloop()