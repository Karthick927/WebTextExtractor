import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import scrolledtext, messagebox, END


class WebTextExtractorApp:
    """
    A tkinter-based GUI application for extracting all visible text content
    from a specified webpage URL using requests and BeautifulSoup.
    """

    def __init__(self, master):
        # 1. Main Window Setup
        self.master = master
        master.title("Web Text Extractor")
        master.geometry("800x650")
        master.configure(bg='#f0f0f0')

        # 2. Styling Variables (simplified for standard tkinter)
        PAD = 10
        FONT_TITLE = ('Arial', 16, 'bold')
        FONT_LABEL = ('Arial', 10)

        # 3. URL Input Frame
        url_frame = tk.Frame(master, padx=PAD, pady=PAD, bg='#f0f0f0')
        url_frame.pack(fill='x')

        tk.Label(url_frame, text="Target URL:", font=FONT_LABEL, bg='#f0f0f0').pack(side='left', padx=(0, 5))

        self.url_entry = tk.Entry(url_frame, width=80, font=FONT_LABEL, relief=tk.FLAT, bd=2)
        # Set the default URL from the previous file
        default_url = "https://www.amjaincollege.edu.in/"
        self.url_entry.insert(0, default_url)
        self.url_entry.pack(side='left', fill='x', expand=True, padx=(0, 10))

        # 4. Extract Button
        self.extract_button = tk.Button(
            url_frame,
            text="Extract Text",
            command=self.extract_action,
            font=FONT_LABEL,
            bg='#4CAF50',
            fg='white',
            activebackground='#45a049',
            activeforeground='white',
            relief=tk.RAISED,
            bd=3
        )
        self.extract_button.pack(side='right')

        # 5. Status Label
        self.status_label = tk.Label(master, text="Ready.", fg='gray', font=FONT_LABEL, bg='#f0f0f0')
        self.status_label.pack(pady=(0, 5))

        # 6. Output Text Area
        tk.Label(master, text="Extracted Content:", font=FONT_TITLE, bg='#f0f0f0').pack(pady=(10, 5))

        self.output_text = scrolledtext.ScrolledText(
            master,
            wrap=tk.WORD,
            width=80,
            height=25,
            font=('Consolas', 10),
            bg='#ffffff',
            relief=tk.FLAT,
            bd=5
        )
        self.output_text.pack(padx=PAD, pady=PAD, fill='both', expand=True)

    def extract_action(self):
        """
        Handles the button click event. Fetches the URL and updates the GUI.
        """
        url = self.url_entry.get().strip()
        self.output_text.delete('1.0', END)  # Clear previous content

        if not url.startswith('http'):
            url = 'https://' + url
            self.url_entry.delete(0, END)
            self.url_entry.insert(0, url)

        if not url:
            messagebox.showwarning("Input Error", "Please enter a valid URL.")
            return

        self.status_label.config(text="Status: Fetching and parsing...", fg='blue')
        self.extract_button.config(state=tk.DISABLED, text="Working...")
        self.master.update()  # Force GUI update to show loading status

        # Since Python's requests library is synchronous, we run the scraping
        # logic directly. For very large pages, this might cause a momentary freeze.
        extracted_content = self._scrape_url(url)

        # Update the UI after scraping is complete
        self.extract_button.config(state=tk.NORMAL, text="Extract Text")

        if extracted_content.startswith("[ERROR]"):
            self.output_text.insert(END, extracted_content)
            self.status_label.config(text="Status: Failed to extract.", fg='red')
            messagebox.showerror("Extraction Error", "Extraction failed. Check output window.")
        else:
            self.output_text.insert(END, extracted_content)
            self.status_label.config(text="Status: Extraction Complete.", fg='green')

    def _scrape_url(self, url):
        """
        Core scraping logic, adapted from the original script to return text
        instead of printing.
        """
        try:
            # 1. Make the HTTP GET request
            response = requests.get(url, timeout=15)
            response.raise_for_status()  # Raise exception for bad status codes

        except requests.exceptions.RequestException as e:
            return f"[ERROR] Failed to fetch the URL:\n{e}"

        # 2. Parse the HTML content
        try:
            soup = BeautifulSoup(response.content, 'html.parser')
        except Exception as e:
            return f"[ERROR] Failed to parse HTML content:\n{e}"

        # 3. Extract all visible text data
        all_text = soup.get_text(separator='\n\n', strip=True)

        if all_text:
            return all_text
        else:
            return "The page was accessed successfully, but no readable text content was found."


if __name__ == '__main__':
    # Check if necessary libraries are installed
    try:
        root = tk.Tk()
        app = WebTextExtractorApp(root)
        root.mainloop()
    except Exception as e:
        # This catch is mostly for environments where tkinter or the imported libs fail
        messagebox.showerror("Application Error",
                             f"An error occurred during startup. Ensure 'requests' and 'beautifulsoup4' are installed.\nError: {e}")
