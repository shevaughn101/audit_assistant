import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import threading
import logging
from audit_assistant import ai_audit_tool, configure_api

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AIAuditAssistantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Audit Assistant - Professional Services Edition")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Configure style
        self.root.configure(bg='#f0f0f0')
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TLabel', background='#f0f0f0', font=('Segoe UI', 10))
        style.configure('TButton', font=('Segoe UI', 10))
        style.configure('Header.TLabel', background='#f0f0f0', font=('Segoe UI', 14, 'bold'), foreground='#1f5496')
        
        self.api_key = None
        self.document_path = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface"""
        
        # Header
        header_frame = ttk.Frame(self.root)
        header_frame.pack(fill=tk.X, padx=20, pady=10)
        
        header_label = ttk.Label(header_frame, text="🚀 AI Audit Assistant", style='Header.TLabel')
        header_label.pack(side=tk.LEFT)
        
        subtitle = ttk.Label(header_frame, text="Identify High-Value AI Solutions for Professional Services", 
                            font=('Segoe UI', 9), foreground='#666666')
        subtitle.pack(side=tk.LEFT, padx=20)
        
        # Configuration Frame
        config_frame = ttk.LabelFrame(self.root, text="Configuration", padding=15)
        config_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # API Key
        ttk.Label(config_frame, text="Gemini API Key:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.api_key_entry = ttk.Entry(config_frame, width=50, show="•")
        self.api_key_entry.grid(row=0, column=1, sticky=tk.EW, padx=10, pady=5)
        ttk.Button(config_frame, text="Load from Environment", command=self.load_api_key).grid(row=0, column=2, padx=5)
        
        config_frame.columnconfigure(1, weight=1)
        
        # Document Selection Frame
        doc_frame = ttk.LabelFrame(self.root, text="Document Selection", padding=15)
        doc_frame.pack(fill=tk.X, padx=20, pady=10)
        
        ttk.Label(doc_frame, text="Document Path:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.doc_path_label = ttk.Label(doc_frame, text="No document selected", foreground='#999999')
        self.doc_path_label.grid(row=0, column=1, sticky=tk.EW, padx=10, pady=5)
        ttk.Button(doc_frame, text="Browse", command=self.select_document).grid(row=0, column=2, padx=5)
        
        doc_frame.columnconfigure(1, weight=1)
        
        # Query Frame
        query_frame = ttk.LabelFrame(self.root, text="Analysis Query", padding=15)
        query_frame.pack(fill=tk.BOTH, expand=False, padx=20, pady=10)
        
        ttk.Label(query_frame, text="Ask a specific question about the document:").pack(anchor=tk.W)
        self.query_text = tk.Text(query_frame, height=3, width=80, font=('Segoe UI', 10), wrap=tk.WORD)
        self.query_text.pack(fill=tk.BOTH, expand=True, pady=5)
        self.query_text.insert('1.0', "How can we embed AI to improve efficiency in this process?")
        
        # Results Frame
        results_frame = ttk.LabelFrame(self.root, text="Analysis Results", padding=15)
        results_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, height=15, width=80, 
                                                      font=('Segoe UI', 10), wrap=tk.WORD)
        self.results_text.pack(fill=tk.BOTH, expand=True)
        self.results_text.insert('1.0', "Results will appear here after analysis...")
        self.results_text.config(state=tk.DISABLED)
        
        # Button Frame
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill=tk.X, padx=20, pady=15)
        
        self.analyze_button = ttk.Button(button_frame, text="🔍 Analyze Document", command=self.analyze)
        self.analyze_button.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="📋 Copy Results", command=self.copy_results).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="💾 Save Results", command=self.save_results).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear).pack(side=tk.LEFT, padx=5)
        
        # Status Bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, 
                              font=('Segoe UI', 9), foreground='#666666')
        status_bar.pack(fill=tk.X, side=tk.BOTTOM, padx=5, pady=5)
    
    def load_api_key(self):
        """Load API key from environment variable"""
        import os
        api_key = os.getenv('GEMINI_API_KEY')
        if api_key:
            self.api_key_entry.delete(0, tk.END)
            self.api_key_entry.insert(0, api_key)
            self.api_key = api_key
            self.status_var.set("✓ API key loaded from environment")
            messagebox.showinfo("Success", "API key loaded from GEMINI_API_KEY environment variable")
        else:
            messagebox.showwarning("Not Found", "GEMINI_API_KEY environment variable not set")
    
    def select_document(self):
        """Open file dialog to select document"""
        filename = filedialog.askopenfilename(
            title="Select Document",
            filetypes=[("Text files", "*.txt"), ("PDF files", "*.pdf"), ("Word files", "*.docx"), ("All files", "*.*")]
        )
        if filename:
            self.document_path = filename
            self.doc_path_label.config(text=filename, foreground='#000000')
            self.status_var.set(f"Document selected: {filename}")
    
    def analyze(self):
        """Analyze the selected document"""
        # Validate inputs
        api_key = self.api_key_entry.get().strip()
        if not api_key:
            messagebox.showerror("Error", "Please enter your Gemini API key")
            return
        
        if not self.document_path:
            messagebox.showerror("Error", "Please select a document")
            return
        
        query = self.query_text.get('1.0', tk.END).strip()
        if not query:
            messagebox.showerror("Error", "Please enter a query")
            return
        
        # Store API key
        self.api_key = api_key
        
        # Run analysis in background thread
        self.analyze_button.config(state=tk.DISABLED)
        self.status_var.set("⏳ Analyzing document... Please wait")
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete('1.0', tk.END)
        self.results_text.insert('1.0', "🔄 Processing your request... This may take a moment.\n\n")
        self.results_text.config(state=tk.DISABLED)
        
        thread = threading.Thread(target=self._analyze_thread, args=(api_key, self.document_path, query))
        thread.daemon = True
        thread.start()
    
    def _analyze_thread(self, api_key, doc_path, query):
        """Background thread for analysis"""
        try:
            result = ai_audit_tool(doc_path, query, api_key)
            
            # Update UI
            self.results_text.config(state=tk.NORMAL)
            self.results_text.delete('1.0', tk.END)
            self.results_text.insert('1.0', result)
            self.results_text.config(state=tk.DISABLED)
            
            self.status_var.set("✓ Analysis complete")
            self.analyze_button.config(state=tk.NORMAL)
            
        except Exception as e:
            error_msg = f"Error during analysis: {str(e)}"
            self.results_text.config(state=tk.NORMAL)
            self.results_text.delete('1.0', tk.END)
            self.results_text.insert('1.0', error_msg)
            self.results_text.config(state=tk.DISABLED)
            
            self.status_var.set("❌ Analysis failed")
            self.analyze_button.config(state=tk.NORMAL)
    
    def copy_results(self):
        """Copy results to clipboard"""
        content = self.results_text.get('1.0', tk.END)
        if content.strip():
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self.status_var.set("✓ Results copied to clipboard")
            messagebox.showinfo("Success", "Results copied to clipboard")
        else:
            messagebox.showwarning("Empty", "No results to copy")
    
    def save_results(self):
        """Save results to file"""
        content = self.results_text.get('1.0', tk.END)
        if not content.strip():
            messagebox.showwarning("Empty", "No results to save")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w') as f:
                    f.write(content)
                self.status_var.set(f"✓ Results saved to {filename}")
                messagebox.showinfo("Success", f"Results saved successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save: {str(e)}")
    
    def clear(self):
        """Clear all fields"""
        self.api_key_entry.delete(0, tk.END)
        self.query_text.delete('1.0', tk.END)
        self.query_text.insert('1.0', "How can we embed AI to improve efficiency in this process?")
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete('1.0', tk.END)
        self.results_text.insert('1.0', "Results will appear here after analysis...")
        self.results_text.config(state=tk.DISABLED)
        self.status_var.set("Cleared")


def main():
    root = tk.Tk()
    app = AIAuditAssistantGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
