import csv
import random
import tkinter as tk
from tkinter import ttk, filedialog, messagebox


class Contact:
    def __init__(self, name, phone_number, email, category='General', favorite=False, notes=''):
        self.name = name
        self.phone_number = phone_number
        self.email = email
        self.category = category
        self.favorite = favorite
        self.notes = notes


class ContactBook:
    def __init__(self):
        self.contacts = []
        self.selected_contact_name = None
        self.root = tk.Tk()
        self.root.title('Smart Contact Book')
        self.root.geometry('860x620')
        self.root.configure(bg='#e8f2fc')
        self._create_styles()
        self._create_widgets()
        self._refresh_contacts()

    def _create_styles(self):
        style = ttk.Style(self.root)
        style.theme_use('clam')
        style.configure('Header.TLabel', background='#305e7d', foreground='white', font=('Segoe UI', 18, 'bold'))
        style.configure('Section.TFrame', background='#e8f2fc')
        style.configure('Card.TFrame', background='white', relief='flat')
        style.configure('TLabel', background='#e8f2fc', foreground='#2e3d59', font=('Segoe UI', 10))
        style.configure('TEntry', fieldbackground='white', foreground='#2e3d59', padding=6)
        style.configure('TCombobox', fieldbackground='white', foreground='#2e3d59')
        style.configure('TButton', font=('Segoe UI', 10, 'bold'), padding=8)
        style.configure('Add.TButton', background='#4ea96d', foreground='white')
        style.map('Add.TButton', background=[('active', '#3f8a5a')])
        style.configure('Update.TButton', background='#f0a14b', foreground='white')
        style.map('Update.TButton', background=[('active', '#d6873e')])
        style.configure('Delete.TButton', background='#d85454', foreground='white')
        style.map('Delete.TButton', background=[('active', '#b84242')])
        style.configure('Search.TButton', background='#4c7cd8', foreground='white')
        style.map('Search.TButton', background=[('active', '#3b66bc')])
        style.configure('Clear.TButton', background='#8c98b6', foreground='white')
        style.map('Clear.TButton', background=[('active', '#6f7a98')])
        style.configure('Save.TButton', background='#3a8f8a', foreground='white')
        style.map('Save.TButton', background=[('active', '#2c7371')])
        style.configure('Load.TButton', background='#6f5bbd', foreground='white')
        style.map('Load.TButton', background=[('active', '#57479d')])
        style.configure('Exit.TButton', background='#c95f5f', foreground='white')
        style.map('Exit.TButton', background=[('active', '#a54949')])
        style.configure('Stats.TLabel', background='#f5f8ff', foreground='#1f3046', font=('Segoe UI', 10, 'bold'))
        style.configure('Treeview.Heading', font=('Segoe UI', 10, 'bold'), background='#dde7ff', foreground='#1b2c49')
        style.configure('Treeview', rowheight=26, font=('Segoe UI', 10), fieldbackground='white', background='white')

    def _create_widgets(self):
        header_frame = ttk.Frame(self.root, style='Header.TLabel', padding=(20, 18))
        header_frame.pack(fill='x')
        header_label = ttk.Label(header_frame, text='Smart Contact Book', style='Header.TLabel')
        header_label.pack(side='left', padx=(12, 0))

        top_frame = ttk.Frame(self.root, style='Section.TFrame', padding=14)
        top_frame.pack(fill='x', padx=16, pady=(14, 10))

        form_frame = ttk.Frame(top_frame, style='Card.TFrame', padding=16)
        form_frame.pack(fill='x')

        name_label = ttk.Label(form_frame, text='Name:')
        name_label.grid(row=0, column=0, sticky='w', padx=(0, 8), pady=4)
        self.name_entry = ttk.Entry(form_frame, width=30)
        self.name_entry.grid(row=0, column=1, pady=4, sticky='w')

        phone_label = ttk.Label(form_frame, text='Phone:')
        phone_label.grid(row=0, column=2, sticky='w', padx=(18, 8), pady=4)
        self.phone_entry = ttk.Entry(form_frame, width=25)
        self.phone_entry.grid(row=0, column=3, pady=4, sticky='w')

        email_label = ttk.Label(form_frame, text='Email:')
        email_label.grid(row=1, column=0, sticky='w', padx=(0, 8), pady=4)
        self.email_entry = ttk.Entry(form_frame, width=30)
        self.email_entry.grid(row=1, column=1, pady=4, sticky='w')

        category_label = ttk.Label(form_frame, text='Category:')
        category_label.grid(row=1, column=2, sticky='w', padx=(18, 8), pady=4)
        self.category_combo = ttk.Combobox(form_frame, values=['General', 'Work', 'Family', 'Friend', 'Emergency'], state='readonly', width=23)
        self.category_combo.set('General')
        self.category_combo.grid(row=1, column=3, pady=4, sticky='w')

        self.favorite_var = tk.BooleanVar(value=False)
        favorite_check = ttk.Checkbutton(form_frame, text='Favorite', variable=self.favorite_var)
        favorite_check.grid(row=2, column=0, sticky='w', pady=(8, 4), padx=(0, 8), columnspan=2)

        notes_label = ttk.Label(form_frame, text='Notes:')
        notes_label.grid(row=3, column=0, sticky='nw', pady=(4, 0), padx=(0, 8))
        self.notes_text = tk.Text(form_frame, width=60, height=4, wrap='word', relief='solid', bd=1)
        self.notes_text.grid(row=3, column=1, columnspan=3, pady=(4, 0), sticky='w')

        button_frame = ttk.Frame(top_frame, style='Section.TFrame')
        button_frame.pack(fill='x', pady=(12, 0))

        add_button = ttk.Button(button_frame, text='Add Contact', style='Add.TButton', command=self._add_contact)
        add_button.grid(row=0, column=0, padx=4, pady=2)

        update_button = ttk.Button(button_frame, text='Update Contact', style='Update.TButton', command=self._update_contact)
        update_button.grid(row=0, column=1, padx=4, pady=2)

        delete_button = ttk.Button(button_frame, text='Delete Contact', style='Delete.TButton', command=self._delete_contact)
        delete_button.grid(row=0, column=2, padx=4, pady=2)

        search_button = ttk.Button(button_frame, text='Search Contact', style='Search.TButton', command=self._search_contact)
        search_button.grid(row=0, column=3, padx=4, pady=2)

        clear_button = ttk.Button(button_frame, text='Clear Selection', style='Clear.TButton', command=self._clear_form)
        clear_button.grid(row=0, column=4, padx=4, pady=2)

        stats_frame = ttk.Frame(self.root, style='Section.TFrame', padding=12)
        stats_frame.pack(fill='x', padx=16, pady=(0, 10))

        self.total_label = ttk.Label(stats_frame, text='Total Contacts: 0', style='Stats.TLabel')
        self.total_label.grid(row=0, column=0, sticky='w', padx=4)

        self.category_label = ttk.Label(stats_frame, text='Categories: General', style='Stats.TLabel')
        self.category_label.grid(row=0, column=1, sticky='w', padx=18)

        self.favorite_label = ttk.Label(stats_frame, text='Favorites: 0', style='Stats.TLabel')
        self.favorite_label.grid(row=0, column=2, sticky='w', padx=18)

        self.suggestion_label = ttk.Label(stats_frame, text='Suggestion: Reach out to someone today!', style='Stats.TLabel')
        self.suggestion_label.grid(row=0, column=3, sticky='w', padx=18)

        filter_label = ttk.Label(stats_frame, text='Filter:')
        filter_label.grid(row=1, column=0, sticky='w', padx=4, pady=(10, 0))

        self.filter_category_combo = ttk.Combobox(stats_frame, values=['All', 'General', 'Work', 'Family', 'Friend', 'Emergency'], state='readonly', width=18)
        self.filter_category_combo.set('All')
        self.filter_category_combo.grid(row=1, column=1, sticky='w', padx=(4, 8), pady=(10, 0))
        self.filter_category_combo.bind('<<ComboboxSelected>>', lambda event: self._refresh_contacts())

        self.favorite_filter_var = tk.BooleanVar(value=False)
        favorite_filter = ttk.Checkbutton(stats_frame, text='Favorites only', variable=self.favorite_filter_var, command=self._refresh_contacts)
        favorite_filter.grid(row=1, column=2, sticky='w', padx=4, pady=(10, 0))

        surprise_button = ttk.Button(stats_frame, text='Surprise Me', style='Search.TButton', command=self._show_random_contact)
        surprise_button.grid(row=1, column=3, sticky='w', padx=4, pady=(10, 0))

        table_frame = ttk.Frame(self.root, style='Section.TFrame', padding=10)
        table_frame.pack(fill='both', expand=True, padx=16, pady=(0, 16))

        columns = ('Name', 'Phone', 'Email', 'Category', 'Favorite')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', selectmode='browse')
        for col in columns:
            width = 190 if col == 'Email' else 100 if col == 'Favorite' else 150
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor='w', width=width)

        self.tree.bind('<<TreeviewSelect>>', self._on_select)
        self.tree.tag_configure('Work', background='#e3f1ff')
        self.tree.tag_configure('Family', background='#fff1ea')
        self.tree.tag_configure('Friend', background='#e8fff0')
        self.tree.tag_configure('Emergency', background='#ffe8e8')
        self.tree.tag_configure('General', background='#f9f5ff')

        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        footer_frame = ttk.Frame(self.root, style='Section.TFrame', padding=(14, 10))
        footer_frame.pack(fill='x', padx=16, pady=(0, 10))

        save_button = ttk.Button(footer_frame, text='Save Contacts', style='Save.TButton', command=self._save_contacts)
        save_button.grid(row=0, column=0, padx=4)

        load_button = ttk.Button(footer_frame, text='Load Contacts', style='Load.TButton', command=self._load_contacts)
        load_button.grid(row=0, column=1, padx=4)

        vcard_button = ttk.Button(footer_frame, text='Export vCard', style='Save.TButton', command=self._export_vcard)
        vcard_button.grid(row=0, column=2, padx=4)

        exit_button = ttk.Button(footer_frame, text='Exit', style='Exit.TButton', command=self.root.quit)
        exit_button.grid(row=0, column=3, padx=4)

    def _add_contact(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        category = self.category_combo.get().strip() or 'General'
        favorite = self.favorite_var.get()
        notes = self.notes_text.get('1.0', tk.END).strip()

        if not name or not phone or not email:
            messagebox.showwarning('Missing details', 'Please fill in Name, Phone, and Email.')
            return

        if self._find_contact(name):
            messagebox.showwarning('Duplicate', 'A contact with this name already exists.')
            return

        contact = Contact(name, phone, email, category, favorite=favorite, notes=notes)
        self.contacts.append(contact)
        self._refresh_contacts()
        self._clear_form()

    def _update_contact(self):
        if not self.selected_contact_name:
            messagebox.showinfo('Select contact', 'Please select a contact from the list first.')
            return

        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        category = self.category_combo.get().strip() or 'General'
        favorite = self.favorite_var.get()
        notes = self.notes_text.get('1.0', tk.END).strip()

        if not name or not phone or not email:
            messagebox.showwarning('Missing details', 'Please fill in Name, Phone, and Email.')
            return

        contact = self._find_contact(self.selected_contact_name)
        if contact:
            contact.name = name
            contact.phone_number = phone
            contact.email = email
            contact.category = category
            contact.favorite = favorite
            contact.notes = notes
            self.selected_contact_name = name
            self._refresh_contacts()
            self._clear_form()
        else:
            messagebox.showerror('Not found', 'Selected contact could not be found.')

    def _delete_contact(self):
        if not self.selected_contact_name:
            messagebox.showinfo('Select contact', 'Please select a contact from the list first.')
            return

        contact = self._find_contact(self.selected_contact_name)
        if contact:
            self.contacts.remove(contact)
            self.selected_contact_name = None
            self._refresh_contacts()
            self._clear_form()

    def _search_contact(self):
        search_name = self.name_entry.get().strip()
        if not search_name:
            messagebox.showinfo('Search', 'Please enter a name to search.')
            return
        contact = self._find_contact(search_name)
        if contact:
            self._select_contact_in_list(contact.name)
        else:
            messagebox.showinfo('Not found', 'No contact matches that name.')

    def _save_contacts(self):
        filename = filedialog.asksaveasfilename(defaultextension='.csv', filetypes=[('CSV files', '*.csv')])
        if not filename:
            return
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Name', 'Phone', 'Email', 'Category', 'Favorite', 'Notes'])
                for contact in self.contacts:
                    writer.writerow([
                        contact.name,
                        contact.phone_number,
                        contact.email,
                        contact.category,
                        '1' if contact.favorite else '0',
                        contact.notes,
                    ])
            messagebox.showinfo('Saved', 'Contacts saved successfully.')
        except Exception as exc:
            messagebox.showerror('Error', f'Could not save file: {exc}')

    def _load_contacts(self):
        filename = filedialog.askopenfilename(filetypes=[('CSV files', '*.csv')])
        if not filename:
            return
        try:
            with open(filename, 'r', newline='', encoding='utf-8') as file:
                reader = csv.reader(file)
                self.contacts.clear()
                for parts in reader:
                    if not parts:
                        continue
                    normalized = [p.strip() for p in parts]
                    if normalized[0].lower() == 'name' and 'phone' in [x.lower() for x in normalized]:
                        continue
                    if len(normalized) >= 6:
                        name, phone, email, category, favorite, notes = normalized[:6]
                    elif len(normalized) == 5:
                        name, phone, email, category, favorite = normalized
                        notes = ''
                    elif len(normalized) == 4:
                        name, phone, email, category = normalized
                        favorite = '0'
                        notes = ''
                    elif len(normalized) == 3:
                        name, phone, email = normalized
                        category = 'General'
                        favorite = '0'
                        notes = ''
                    else:
                        continue
                    self.contacts.append(Contact(name, phone, email, category, favorite=(favorite == '1'), notes=notes))
            self._refresh_contacts()
            messagebox.showinfo('Loaded', 'Contacts loaded successfully.')
        except Exception as exc:
            messagebox.showerror('Error', f'Could not load file: {exc}')

    def _find_contact(self, name):
        return next((contact for contact in self.contacts if contact.name.lower() == name.lower()), None)

    def _on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        row = self.tree.item(selected[0])['values']
        if row:
            self.selected_contact_name = row[0]
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, row[0])
            self.phone_entry.delete(0, tk.END)
            self.phone_entry.insert(0, row[1])
            self.email_entry.delete(0, tk.END)
            self.email_entry.insert(0, row[2])
            self.category_combo.set(row[3])
            self.favorite_var.set(row[4] == '★')
            contact = self._find_contact(row[0])
            self.notes_text.delete('1.0', tk.END)
            if contact:
                self.notes_text.insert('1.0', contact.notes)

    def _select_contact_in_list(self, name):
        for item in self.tree.get_children():
            values = self.tree.item(item)['values']
            if values and values[0].lower() == name.lower():
                self.tree.selection_set(item)
                self.tree.focus(item)
                self.tree.see(item)
                self._on_select(None)
                return

    def _get_filtered_contacts(self):
        filtered = list(self.contacts)
        category = self.filter_category_combo.get()
        if category and category != 'All':
            filtered = [contact for contact in filtered if contact.category == category]
        if self.favorite_filter_var.get():
            filtered = [contact for contact in filtered if contact.favorite]
        return filtered

    def _clear_form(self):
        self.selected_contact_name = None
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.category_combo.set('General')
        self.favorite_var.set(False)
        self.notes_text.delete('1.0', tk.END)
        self.tree.selection_remove(self.tree.selection())

    def _refresh_contacts(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        visible_contacts = self._get_filtered_contacts()
        for contact in visible_contacts:
            tag = contact.category if contact.category in {'Work', 'Family', 'Friend', 'Emergency', 'General'} else 'General'
            favorite_symbol = '★' if contact.favorite else ''
            self.tree.insert('', tk.END, values=(contact.name, contact.phone_number, contact.email, contact.category, favorite_symbol), tags=(tag,))
        self.total_label.config(text=f'Total Contacts: {len(self.contacts)}')
        self.favorite_label.config(text=f'Favorites: {sum(1 for contact in self.contacts if contact.favorite)}')
        categories = sorted({contact.category for contact in self.contacts})
        self.category_label.config(text=f'Categories: {", ".join(categories) if categories else "General"}')
        self.suggestion_label.config(text=self._generate_suggestion_text(visible_contacts))

    def _generate_suggestion_text(self, available_contacts):
        if not self.contacts:
            return 'Suggestion: Add a contact to get started!'
        if not available_contacts:
            return 'Suggestion: Adjust filters to show contacts.'
        favorites = [contact for contact in available_contacts if contact.favorite]
        target = random.choice(favorites or available_contacts)
        if target.favorite:
            return f'Suggestion: Send a quick message to favorite {target.name}.'
        return f'Suggestion: Reach out to {target.name} today!'

    def _show_random_contact(self):
        contacts = self._get_filtered_contacts()
        if not contacts:
            messagebox.showinfo('Surprise Me', 'No contacts available for a surprise selection.')
            return
        contact = random.choice(contacts)
        self._select_contact_in_list(contact.name)
        messagebox.showinfo('Surprise Me', f'Why not reconnect with {contact.name} now?')

    def _export_vcard(self):
        if not self.selected_contact_name:
            messagebox.showinfo('Export vCard', 'Select a contact before exporting a vCard.')
            return
        contact = self._find_contact(self.selected_contact_name)
        if not contact:
            messagebox.showerror('Error', 'Selected contact could not be found.')
            return
        filename = filedialog.asksaveasfilename(defaultextension='.vcf', filetypes=[('vCard files', '*.vcf')])
        if not filename:
            return
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                file.write('BEGIN:VCARD\nVERSION:3.0\n')
                file.write(f'FN:{contact.name}\n')
                file.write(f'TEL;TYPE=CELL:{contact.phone_number}\n')
                file.write(f'EMAIL;TYPE=INTERNET:{contact.email}\n')
                file.write(f'NOTE:{contact.notes}\n')
                file.write(f'CATEGORIES:{contact.category}\n')
                file.write('END:VCARD\n')
            messagebox.showinfo('Exported', 'vCard exported successfully.')
        except Exception as exc:
            messagebox.showerror('Error', f'Could not export vCard: {exc}')

    def run(self):
        self.root.mainloop()


if __name__ == '__main__':
    contact_book = ContactBook()
    contact_book.run()

    

