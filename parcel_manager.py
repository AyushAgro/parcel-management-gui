import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
from datetime import datetime
import sqlite3

class ParcelManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Parcel Management System")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Database initialization
        self.init_database()
        
        # Variables
        self.tracking_var = tk.StringVar()
        self.sender_var = tk.StringVar()
        self.recipient_var = tk.StringVar()
        self.address_var = tk.StringVar()
        self.weight_var = tk.StringVar()
        self.status_var = tk.StringVar()
        
        self.setup_ui()
        self.load_parcels()
    
    def init_database(self):
        """Initialize SQLite database"""
        self.conn = sqlite3.connect('parcels.db')
        self.cursor = self.conn.cursor()
        
        # Create parcels table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS parcels (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tracking_number TEXT UNIQUE,
                sender TEXT,
                recipient TEXT,
                address TEXT,
                weight REAL,
                status TEXT,
                created_date TEXT,
                updated_date TEXT
            )
        ''')
        self.conn.commit()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Parcel Management System", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input fields
        self.create_input_fields(main_frame)
        
        # Buttons
        self.create_buttons(main_frame)
        
        # Treeview for displaying parcels
        self.create_treeview(main_frame)
    
    def create_input_fields(self, parent):
        """Create input fields"""
        # Tracking Number
        ttk.Label(parent, text="Tracking Number:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(parent, textvariable=self.tracking_var, width=30).grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Sender
        ttk.Label(parent, text="Sender:").grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(parent, textvariable=self.sender_var, width=30).grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Recipient
        ttk.Label(parent, text="Recipient:").grid(row=3, column=0, sticky=tk.W, pady=5)
        ttk.Entry(parent, textvariable=self.recipient_var, width=30).grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Address
        ttk.Label(parent, text="Address:").grid(row=4, column=0, sticky=tk.W, pady=5)
        ttk.Entry(parent, textvariable=self.address_var, width=30).grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Weight
        ttk.Label(parent, text="Weight (kg):").grid(row=5, column=0, sticky=tk.W, pady=5)
        ttk.Entry(parent, textvariable=self.weight_var, width=30).grid(row=5, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Status
        ttk.Label(parent, text="Status:").grid(row=6, column=0, sticky=tk.W, pady=5)
        status_combo = ttk.Combobox(parent, textvariable=self.status_var, 
                                   values=["Pending", "In Transit", "Delivered", "Returned"], 
                                   width=27)
        status_combo.grid(row=6, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        status_combo.set("Pending")
    
    def create_buttons(self, parent):
        """Create action buttons"""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=7, column=0, columnspan=3, pady=20)
        
        ttk.Button(button_frame, text="Add Parcel", command=self.add_parcel).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Update Parcel", command=self.update_parcel).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete Parcel", command=self.delete_parcel).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear Fields", command=self.clear_fields).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Export Data", command=self.export_data).pack(side=tk.LEFT, padx=5)
    
    def create_treeview(self, parent):
        """Create treeview for displaying parcels"""
        # Treeview frame
        tree_frame = ttk.Frame(parent)
        tree_frame.grid(row=8, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(20, 0))
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)
        
        # Create Treeview
        columns = ('Tracking', 'Sender', 'Recipient', 'Address', 'Weight', 'Status', 'Created')
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=10)
        
        # Define headings
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
    
    def add_parcel(self):
        """Add a new parcel to the database"""
        if not self.validate_inputs():
            return
        
        try:
            current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.cursor.execute('''
                INSERT INTO parcels (tracking_number, sender, recipient, address, weight, status, created_date, updated_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                self.tracking_var.get(),
                self.sender_var.get(),
                self.recipient_var.get(),
                self.address_var.get(),
                float(self.weight_var.get()),
                self.status_var.get(),
                current_date,
                current_date
            ))
            self.conn.commit()
            self.load_parcels()
            self.clear_fields()
            messagebox.showinfo("Success", "Parcel added successfully!")
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Tracking number already exists!")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid weight!")
    
    def update_parcel(self):
        """Update selected parcel"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a parcel to update!")
            return
        
        if not self.validate_inputs():
            return
        
        try:
            current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            tracking_number = self.tree.item(selected_item[0])['values'][0]
            
            self.cursor.execute('''
                UPDATE parcels 
                SET sender=?, recipient=?, address=?, weight=?, status=?, updated_date=?
                WHERE tracking_number=?
            ''', (
                self.sender_var.get(),
                self.recipient_var.get(),
                self.address_var.get(),
                float(self.weight_var.get()),
                self.status_var.get(),
                current_date,
                tracking_number
            ))
            self.conn.commit()
            self.load_parcels()
            self.clear_fields()
            messagebox.showinfo("Success", "Parcel updated successfully!")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid weight!")
    
    def delete_parcel(self):
        """Delete selected parcel"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a parcel to delete!")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this parcel?"):
            tracking_number = self.tree.item(selected_item[0])['values'][0]
            self.cursor.execute('DELETE FROM parcels WHERE tracking_number=?', (tracking_number,))
            self.conn.commit()
            self.load_parcels()
            self.clear_fields()
            messagebox.showinfo("Success", "Parcel deleted successfully!")
    
    def load_parcels(self):
        """Load parcels from database into treeview"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Load from database
        self.cursor.execute('SELECT tracking_number, sender, recipient, address, weight, status, created_date FROM parcels ORDER BY created_date DESC')
        parcels = self.cursor.fetchall()
        
        for parcel in parcels:
            self.tree.insert('', 'end', values=parcel)
    
    def on_select(self, event):
        """Handle treeview selection"""
        selected_item = self.tree.selection()
        if selected_item:
            values = self.tree.item(selected_item[0])['values']
            self.tracking_var.set(values[0])
            self.sender_var.set(values[1])
            self.recipient_var.set(values[2])
            self.address_var.set(values[3])
            self.weight_var.set(str(values[4]))
            self.status_var.set(values[5])
    
    def clear_fields(self):
        """Clear all input fields"""
        self.tracking_var.set("")
        self.sender_var.set("")
        self.recipient_var.set("")
        self.address_var.set("")
        self.weight_var.set("")
        self.status_var.set("Pending")
    
    def validate_inputs(self):
        """Validate input fields"""
        if not self.tracking_var.get().strip():
            messagebox.showerror("Error", "Please enter tracking number!")
            return False
        if not self.sender_var.get().strip():
            messagebox.showerror("Error", "Please enter sender name!")
            return False
        if not self.recipient_var.get().strip():
            messagebox.showerror("Error", "Please enter recipient name!")
            return False
        if not self.address_var.get().strip():
            messagebox.showerror("Error", "Please enter address!")
            return False
        if not self.weight_var.get().strip():
            messagebox.showerror("Error", "Please enter weight!")
            return False
        try:
            float(self.weight_var.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid weight!")
            return False
        return True
    
    def export_data(self):
        """Export parcel data to JSON file"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            self.cursor.execute('SELECT * FROM parcels')
            parcels = self.cursor.fetchall()
            
            data = []
            for parcel in parcels:
                data.append({
                    'id': parcel[0],
                    'tracking_number': parcel[1],
                    'sender': parcel[2],
                    'recipient': parcel[3],
                    'address': parcel[4],
                    'weight': parcel[5],
                    'status': parcel[6],
                    'created_date': parcel[7],
                    'updated_date': parcel[8]
                })
            
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            
            messagebox.showinfo("Success", f"Data exported to {filename}")

def main():
    root = tk.Tk()
    app = ParcelManager(root)
    root.mainloop()

if __name__ == "__main__":
    main() 