import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets.scrolled import ScrolledText
from tkinter import filedialog, messagebox
import converter

class WordToHtmlApp(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=20)
        self.pack(fill=BOTH, expand=YES)
        self.filename = None
        self.create_widget_elements()

    def create_widget_elements(self):
        """Create the widgets needed to display the application"""
        
        # Title
        title_label = ttk.Label(
            self,
            text="Word to HTML Converter",
            font=("Helvetica", 16, "bold"),
            bootstyle="primary"
        )
        title_label.pack(pady=(0, 20))

        # File Selection Frame
        file_frame = ttk.Frame(self)
        file_frame.pack(fill=X, pady=(0, 10))
        
        self.file_label = ttk.Label(file_frame, text="No file selected", bootstyle="secondary")
        self.file_label.pack(side=LEFT, fill=X, expand=YES, padx=(0, 10))
        
        select_btn = ttk.Button(
            file_frame,
            text="Select Word File",
            command=self.select_file,
            bootstyle="info-outline"
        )
        select_btn.pack(side=RIGHT)

        # Convert Button
        convert_btn = ttk.Button(
            self,
            text="Convert to HTML",
            command=self.convert_file,
            bootstyle="success",
            width=20
        )
        convert_btn.pack(pady=(10, 20))

        # Output Area
        output_label = ttk.Label(self, text="Generated HTML:", font=("Helvetica", 10, "bold"))
        output_label.pack(anchor=W, pady=(0, 5))
        
        self.output_text = ScrolledText(self, height=15, bootstyle="round")
        self.output_text.pack(fill=BOTH, expand=YES, pady=(0, 10))

        # Copy Button
        copy_btn = ttk.Button(
            self,
            text="Copy to Clipboard",
            command=self.copy_to_clipboard,
            bootstyle="primary-outline"
        )
        copy_btn.pack(pady=10)

    def select_file(self):
        filename = filedialog.askopenfilename(
            title="Select Word Document",
            filetypes=[("Word Documents", "*.docx")]
        )
        if filename:
            self.filename = filename
            self.file_label.config(text=filename, bootstyle="default")

    def convert_file(self):
        if not self.filename:
            messagebox.showwarning("Warning", "Please select a file first.")
            return

        try:
            html_content = converter.convert_docx_to_html(self.filename)
            self.output_text.delete("1.0", END)
            self.output_text.insert(END, html_content)
            messagebox.showinfo("Success", "Conversion successful!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to convert file:\n{str(e)}")

    def copy_to_clipboard(self):
        content = self.output_text.get("1.0", END).strip()
        if content:
            self.master.clipboard_clear()
            self.master.clipboard_append(content)
            messagebox.showinfo("Copied", "HTML content copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No content to copy.")

if __name__ == "__main__":
    app = ttk.Window(
        title="Docx to HTML",
        themename="flatly",
        size=(600, 600),
        resizable=(True, True)
    )
    WordToHtmlApp(app)
    app.mainloop()
