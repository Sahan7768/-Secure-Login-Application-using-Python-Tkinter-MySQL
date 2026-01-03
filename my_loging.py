# Import required libraries
from tkinter import*  # For GUI components
from PIL import ImageTk, Image  # For image handling
from tkinter import messagebox  # For displaying message dialogs
import pymysql  # For MySQL database connection

# Main login form class
class my_logingClass:
    def __init__(self,root):
        # Initialize the main window
        self.root = root
        
        # Load image to get its dimensions
        try:
            img = Image.open("1.jpg")
            window_width, window_height = img.size
        except:
            # Default size if image not found
            window_width = 1200
            window_height = 700
        
        # Get screen dimensions to center the window
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Calculate position to center window on screen
        x_position = (screen_width - window_width) // 2
        y_position = (screen_height - window_height) // 2
        
        # Set window geometry (width x height + x_position + y_position)
        self.root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
        self.root.title("🔐 Secure Login System")  # Set window title
        
        self.root.focus_force()  # Force window to get focus
        self.root.resizable(False, False)  # Disable window resizing (fixed size)
        self.root.config(bg='#1a1a2e')  # Dark background color
        
        # Set background to photo if available, otherwise fallback color
        try:
            self.bg_photo = ImageTk.PhotoImage(file="1.jpg")
            Label(self.root, image=self.bg_photo, bd=0).place(x=0, y=0, width=window_width, height=window_height)
        except:
            self.root.configure(bg="#f5f6fa")

        # Initialize variables for username and password
        self.var_username = StringVar()
        self.var_password = StringVar()
        
        # Form dimensions
        form_width = 450
        form_height = 380
        
        # Calculate center position for login form
        x_center = (window_width - form_width) // 2
        y_center = (window_height - form_height) // 2
        
        # Minimal card - no shadow, clean border
        data_frame = Frame(self.root, bg='#ffffff', bd=1, relief=SOLID, highlightthickness=0)
        data_frame.place(x=x_center, y=y_center, width=form_width, height=form_height)
        
        # Content area
        inner_frame = Frame(data_frame, bg='#ffffff')
        inner_frame.place(x=30, y=25, width=390, height=330)
        
        # Heading
        lbl_title = Label(inner_frame, text="Login", font=("Helvetica", 26, 'bold'),
                          bg='#ffffff', fg='#222222')
        lbl_title.place(x=0, y=0)
        
        # Subtext
        lbl_sub = Label(inner_frame, text="Enter your credentials", font=("Helvetica", 11),
                        bg='#ffffff', fg='#666666')
        lbl_sub.place(x=0, y=36)
        
        # Username label and input
        Label(inner_frame, text="Username", font=("Helvetica", 11, 'bold'),
              bg='#ffffff', fg='#333333').place(x=0, y=90)
        entry_username = Entry(inner_frame, textvariable=self.var_username,
                               font=("Helvetica", 12), bg='#f4f6fb', fg='#111111',
                               bd=1, relief=SOLID, insertbackground='#111111')
        entry_username.place(x=0, y=118, width=320, height=34)
        entry_username.focus()
        
        # Password label and input
        Label(inner_frame, text="Password", font=("Helvetica", 11, 'bold'),
              bg='#ffffff', fg='#333333').place(x=0, y=172)
        entry_password = Entry(inner_frame, textvariable=self.var_password,
                               font=("Helvetica", 12), bg='#f4f6fb', fg='#111111',
                               bd=1, relief=SOLID, insertbackground='#111111', show='•')
        entry_password.place(x=0, y=200, width=320, height=34)
        
        # Bind Enter key to login
        entry_password.bind('<Return>', lambda e: self.login())
        entry_username.bind('<Return>', lambda e: entry_password.focus())

        # Minimal login button
        login_button = Button(inner_frame, text='Login', command=self.login,
                             font=("Helvetica", 12, 'bold'), bg='#222222', fg='#ffffff',
                             bd=0, cursor='hand2', relief=FLAT, activebackground='#111111',
                             activeforeground='#ffffff')
        login_button.place(x=0, y=255, width=320, height=38)
        
        # Footer text - simple and centered under the card
        lbl_footer = Label(self.root, text="© 2026 Secure Login System", 
                          font=("Helvetica", 9), bg='#f5f6fa', fg='#7a7a7a')
        lbl_footer.place(x=(window_width//2)-90, y=y_center + form_height + 15)
        
    # Login validation method
    def login(self):
        # Validate empty fields
        if self.var_username.get() == "" or self.var_password.get() == "":
            messagebox.showerror("Error", "All fields are required!", parent=self.root)
            return
            
        try:
            # Connect to MySQL database
            sqlcon = pymysql.connect(host="localhost", user='root', password='', database='login')
            cur = sqlcon.cursor()
            
            # Execute SQL query to verify username and password
            cur.execute("SELECT username,password FROM login__data WHERE username = %s AND password = %s", 
                       (self.var_username.get(), self.var_password.get()))
            result = cur.fetchall()
            
            # Check if credentials match database records
            if len(result) > 0:
                # Login successful
                messagebox.showinfo("✓ Login Successful", 
                                   f"Welcome back, {self.var_username.get()}!\n\nYou have successfully logged in.", 
                                   parent=self.root)
                # Clear fields after successful login
                self.var_username.set("")
                self.var_password.set("")
            else:
                # Login failed
                messagebox.showerror("✗ Login Failed", 
                                    "Invalid username or password!\n\nPlease check your credentials and try again.", 
                                    parent=self.root)
                self.var_password.set("")  # Clear password field
            
            # Close database connection
            sqlcon.close()
            
        except Exception as e:
            messagebox.showerror("Database Error", 
                               f"Unable to connect to database!\n\nError: {str(e)}", 
                               parent=self.root)
        
        
        # Alternative hardcoded validation (currently commented out)
        # if self.var_username.get() == 'sahan' and self.var_password.get() == '123':
        #     messagebox.showinfo("Success", "Username and Password are correct........ !")
        # else:
        #     messagebox.showinfo("Error", "Username or Password are incorrect........ !")
        

# Main program execution
if __name__ == "__main__":
    root = Tk()  # Create main window
    obj = my_logingClass(root)  # Create login form object
    root.mainloop()  # Start GUI event loop