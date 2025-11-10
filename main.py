"""
Digital Forensics Tool - Main Application
A comprehensive tool for basic digital forensic tasks including:
- File hash calculation and verification
- Metadata extraction from various file types
- Timeline generation of file access/modification events
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext, simpledialog
import os
import sys
import webbrowser
from pathlib import Path

# Import custom modules
from modules.hash_calculator import HashCalculator
from modules.metadata_extractor import MetadataExtractor
from modules.timeline_generator import TimelineGenerator
from modules.file_type_identifier import FileTypeIdentifier
from modules.file_comparator import FileComparator
from modules.string_searcher import StringSearcher
from modules.hex_viewer import HexViewer
from modules.encoder_decoder import EncoderDecoder
from modules.log_analyzer import LogAnalyzer
from modules.browser_history_analyzer import BrowserHistoryAnalyzer
from modules.email_analyzer import EmailAnalyzer
from modules.image_forensics import ImageForensics
from modules.steganography_detector import SteganographyDetector
from modules.qr_code_scanner import QRCodeScanner
from modules.registry_analyzer import RegistryAnalyzer
from modules.usb_history_analyzer import USBHistoryAnalyzer
from modules.password_hash_analyzer import PasswordHashAnalyzer
from modules.encryption_detector import EncryptionDetector
from modules.packet_analyzer import PacketAnalyzer
from modules.file_carver import FileCarver
from modules.process_analyzer import ProcessAnalyzer
from modules.memory_dump_analyzer import MemoryDumpAnalyzer
from modules.disk_image_analyzer import DiskImageAnalyzer
from modules.file_recovery import FileRecovery


class DigitalForensicsTool:
    # Color scheme - Professional and vibrant
    COLORS = {
        'bg_primary': '#1a1a2e',      # Dark blue-black
        'bg_secondary': '#16213e',    # Darker blue
        'bg_tertiary': '#0f3460',     # Medium dark blue
        'accent_primary': '#00d4ff',   # Cyan
        'accent_secondary': '#00ff88', # Green
        'accent_warning': '#ffaa00',   # Orange
        'accent_danger': '#ff3366',    # Red/Pink
        'text_primary': '#ffffff',     # White
        'text_secondary': '#b0b0b0',  # Light gray
        'text_accent': '#00d4ff',      # Cyan
        'button_bg': '#0f3460',        # Button background
        'button_hover': '#00d4ff',     # Button hover
        'entry_bg': '#0a1929',         # Entry background
        'output_bg': '#0a1929',        # Output background
    }
    
    def __init__(self, root):
        self.root = root
        self.root.title("🔍 Digital Forensics Tool - Professional Edition")
        self.root.geometry("1000x750")
        self.root.resizable(True, True)
        
        # Configure root background
        self.root.configure(bg=self.COLORS['bg_primary'])
        
        # Initialize modules
        self.hash_calculator = HashCalculator()
        self.metadata_extractor = MetadataExtractor()
        self.timeline_generator = TimelineGenerator()
        self.file_type_identifier = FileTypeIdentifier()
        self.file_comparator = FileComparator()
        self.string_searcher = StringSearcher()
        self.hex_viewer = HexViewer()
        self.encoder_decoder = EncoderDecoder()
        self.log_analyzer = LogAnalyzer()
        self.browser_history_analyzer = BrowserHistoryAnalyzer()
        self.email_analyzer = EmailAnalyzer()
        self.image_forensics = ImageForensics()
        self.steganography_detector = SteganographyDetector()
        self.qr_code_scanner = QRCodeScanner()
        self.registry_analyzer = RegistryAnalyzer()
        self.usb_history_analyzer = USBHistoryAnalyzer()
        self.password_hash_analyzer = PasswordHashAnalyzer()
        self.encryption_detector = EncryptionDetector()
        self.packet_analyzer = PacketAnalyzer()
        self.file_carver = FileCarver()
        self.process_analyzer = ProcessAnalyzer()
        self.memory_dump_analyzer = MemoryDumpAnalyzer()
        self.disk_image_analyzer = DiskImageAnalyzer()
        self.file_recovery = FileRecovery()
        
        # Animation variables
        self.title_animation_index = 0
        self.title_colors = ['#00d4ff', '#00ff88', '#ffaa00', '#ff3366', '#9d4edd']
        
        self.setup_styles()
        self.setup_ui()
        self.animate_title()
        
    def setup_styles(self):
        """Configure custom styles for ttk widgets."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Title.TLabel', 
                       background=self.COLORS['bg_primary'],
                       foreground=self.COLORS['accent_primary'],
                       font=('Segoe UI', 24, 'bold'))
        
        style.configure('Heading.TLabel',
                       background=self.COLORS['bg_secondary'],
                       foreground=self.COLORS['text_primary'],
                       font=('Segoe UI', 11, 'bold'))
        
        style.configure('Info.TLabel',
                       background=self.COLORS['bg_secondary'],
                       foreground=self.COLORS['text_secondary'],
                       font=('Segoe UI', 9))
        
        style.configure('Accent.TLabel',
                       background=self.COLORS['bg_secondary'],
                       foreground=self.COLORS['accent_secondary'],
                       font=('Segoe UI', 10, 'bold'))
        
        # Button styles
        style.configure('Primary.TButton',
                       background=self.COLORS['button_bg'],
                       foreground=self.COLORS['text_primary'],
                       font=('Segoe UI', 10, 'bold'),
                       padding=10,
                       borderwidth=0)
        
        style.map('Primary.TButton',
                 background=[('active', self.COLORS['button_hover']),
                           ('pressed', self.COLORS['accent_primary'])])
        
        style.configure('Success.TButton',
                       background=self.COLORS['accent_secondary'],
                       foreground='#000000',
                       font=('Segoe UI', 10, 'bold'),
                       padding=10)
        
        style.map('Success.TButton',
                 background=[('active', '#00cc70')])
        
        style.configure('Warning.TButton',
                       background=self.COLORS['accent_warning'],
                       foreground='#000000',
                       font=('Segoe UI', 10, 'bold'),
                       padding=10)
        
        style.map('Warning.TButton',
                 background=[('active', '#ff9900')])
        
        # Frame styles
        style.configure('Card.TFrame',
                       background=self.COLORS['bg_secondary'],
                       relief='flat')
        
        style.configure('Output.TLabelframe',
                       background=self.COLORS['bg_secondary'],
                       foreground=self.COLORS['accent_primary'],
                       font=('Segoe UI', 10, 'bold'),
                       borderwidth=2,
                       relief='solid')
        
        style.configure('Output.TLabelframe.Label',
                       background=self.COLORS['bg_secondary'],
                       foreground=self.COLORS['accent_primary'],
                       font=('Segoe UI', 10, 'bold'))
        
        # Notebook style - MS Word-like ribbon
        style.configure('TNotebook',
                       background='#f0f0f0',
                       borderwidth=0,
                       tabmargins=[0, 0, 0, 0])
        
        style.configure('TNotebook.Tab',
                       background='#e8e8e8',
                       foreground='#333333',
                       padding=[15, 8],
                       font=('Segoe UI', 9, 'normal'),
                       borderwidth=1,
                       relief='flat',
                       focuscolor='none')
        
        style.map('TNotebook.Tab',
                 background=[('selected', '#ffffff'),
                           ('active', '#f5f5f5')],
                 foreground=[('selected', '#000000'),
                           ('active', '#000000')],
                 expand=[('selected', [1, 1, 1, 0])])
        
        # Tab separator style
        style.configure('TabSeparator.TSeparator',
                       background='#d0d0d0')
        
        # Entry style
        style.configure('Custom.TEntry',
                       fieldbackground=self.COLORS['entry_bg'],
                       foreground=self.COLORS['text_primary'],
                       borderwidth=2,
                       relief='solid')
        
        # Radiobutton style
        style.configure('Custom.TRadiobutton',
                       background=self.COLORS['bg_secondary'],
                       foreground=self.COLORS['text_primary'],
                       font=('Segoe UI', 9))
        
        style.map('Custom.TRadiobutton',
                 background=[('active', self.COLORS['bg_secondary'])],
                 foreground=[('active', self.COLORS['accent_primary'])])
        
        # Checkbutton style
        style.configure('Custom.TCheckbutton',
                       background=self.COLORS['bg_secondary'],
                       foreground=self.COLORS['text_primary'],
                       font=('Segoe UI', 9))
        
        style.map('Custom.TCheckbutton',
                 background=[('active', self.COLORS['bg_secondary'])],
                 foreground=[('active', self.COLORS['accent_secondary'])])
        
    def setup_ui(self):
        # Main container with background
        main_frame = tk.Frame(self.root, bg=self.COLORS['bg_primary'], padx=15, pady=15)
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title frame with gradient effect
        title_frame = tk.Frame(main_frame, bg=self.COLORS['bg_primary'])
        title_frame.grid(row=0, column=0, pady=(0, 20), sticky=(tk.W, tk.E))
        title_frame.columnconfigure(0, weight=1)
        
        # Animated title
        self.title_label = tk.Label(
            title_frame,
            text="🔍 Digital Forensics Tool",
            font=("Segoe UI", 26, "bold"),
            bg=self.COLORS['bg_primary'],
            fg=self.COLORS['accent_primary']
        )
        self.title_label.grid(row=0, column=0, pady=(0, 5))
        
        # Subtitle
        subtitle_label = tk.Label(
            title_frame,
            text="Professional Digital Investigation Suite",
            font=("Segoe UI", 11, "italic"),
            bg=self.COLORS['bg_primary'],
            fg=self.COLORS['text_secondary']
        )
        subtitle_label.grid(row=1, column=0)
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Core Tools
        hash_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(hash_frame, text="🔐 Hash")
        self.setup_hash_tab(hash_frame)
        
        metadata_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(metadata_frame, text="📋 Metadata")
        self.setup_metadata_tab(metadata_frame)
        
        timeline_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(timeline_frame, text="📅 Timeline")
        self.setup_timeline_tab(timeline_frame)
        
        # File Analysis Tools
        filetype_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(filetype_frame, text="🔍 File Type")
        self.setup_filetype_tab(filetype_frame)
        
        compare_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(compare_frame, text="⚖️ Compare")
        self.setup_compare_tab(compare_frame)
        
        search_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(search_frame, text="🔎 Search")
        self.setup_search_tab(search_frame)
        
        hex_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(hex_frame, text="🔢 Hex View")
        self.setup_hex_tab(hex_frame)
        
        # Data Tools
        encode_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(encode_frame, text="🔤 Encode")
        self.setup_encode_tab(encode_frame)
        
        log_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(log_frame, text="📝 Logs")
        self.setup_log_tab(log_frame)
        
        browser_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(browser_frame, text="🌐 Browser")
        self.setup_browser_tab(browser_frame)
        
        email_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(email_frame, text="📧 Email")
        self.setup_email_tab(email_frame)
        
        # Image Tools
        imgforensics_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(imgforensics_frame, text="🖼️ Image")
        self.setup_imgforensics_tab(imgforensics_frame)
        
        stego_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(stego_frame, text="🔐 Stego")
        self.setup_stego_tab(stego_frame)
        
        qr_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(qr_frame, text="📱 QR Code")
        self.setup_qr_tab(qr_frame)
        
        # Security Tools
        hashanalyzer_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(hashanalyzer_frame, text="🔑 Hash ID")
        self.setup_hashanalyzer_tab(hashanalyzer_frame)
        
        encryption_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(encryption_frame, text="🔒 Encrypt")
        self.setup_encryption_tab(encryption_frame)
        
        # System Tools
        registry_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(registry_frame, text="📋 Registry")
        self.setup_registry_tab(registry_frame)
        
        usb_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(usb_frame, text="💾 USB")
        self.setup_usb_tab(usb_frame)
        
        process_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(process_frame, text="⚙️ Process")
        self.setup_process_tab(process_frame)
        
        # Network & Advanced
        packet_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(packet_frame, text="📡 Packets")
        self.setup_packet_tab(packet_frame)
        
        carver_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(carver_frame, text="🗡️ Carver")
        self.setup_carver_tab(carver_frame)
        
        memory_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(memory_frame, text="🧠 Memory")
        self.setup_memory_tab(memory_frame)
        
        disk_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(disk_frame, text="💿 Disk")
        self.setup_disk_tab(disk_frame)
        
        recovery_frame = tk.Frame(self.notebook, bg=self.COLORS['bg_secondary'], padx=15, pady=15)
        self.notebook.add(recovery_frame, text="♻️ Recovery")
        self.setup_recovery_tab(recovery_frame)
        
        # Status bar for tool name
        self.setup_status_bar(main_frame)
        
        # Footer with author info
        self.setup_footer(main_frame)
        
    def animate_title(self):
        """Animate the title with color cycling."""
        if hasattr(self, 'title_label'):
            color = self.title_colors[self.title_animation_index % len(self.title_colors)]
            self.title_label.config(fg=color)
            self.title_animation_index += 1
            self.root.after(800, self.animate_title)
        
    def setup_hash_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(3, weight=1)
        
        # File selection
        file_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        file_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        file_frame.columnconfigure(1, weight=1)
        
        file_label = tk.Label(
            file_frame,
            text="📁 Select File:",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        file_label.grid(row=0, column=0, padx=(0, 10))
        
        self.hash_file_path = tk.StringVar()
        entry = tk.Entry(
            file_frame,
            textvariable=self.hash_file_path,
            state="readonly",
            bg=self.COLORS['entry_bg'],
            fg=self.COLORS['accent_danger'],
            font=("Segoe UI", 9),
            relief='solid',
            borderwidth=2,
            insertbackground=self.COLORS['accent_primary']
        )
        entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10), ipady=5)
        
        browse_btn = tk.Button(
            file_frame,
            text="🔍 Browse",
            command=self.browse_hash_file,
            bg=self.COLORS['button_bg'],
            fg=self.COLORS['text_primary'],
            font=("Segoe UI", 9, "bold"),
            relief='flat',
            padx=15,
            pady=5,
            cursor='hand2',
            activebackground=self.COLORS['button_hover'],
            activeforeground='#000000'
        )
        browse_btn.grid(row=0, column=2)
        self.add_hover_effect(browse_btn, self.COLORS['button_bg'], self.COLORS['button_hover'])
        
        # Tool name label (below file selection)
        tool_name_label = tk.Label(
            file_frame,
            text="🔐 Hash Calculator",
            font=("Segoe UI", 11, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        tool_name_label.grid(row=1, column=0, columnspan=4, pady=(10, 0), sticky=tk.W)
        
        # Hash algorithm selection
        algo_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        algo_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        algo_label = tk.Label(
            algo_frame,
            text="🔑 Hash Algorithm:",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_secondary']
        )
        algo_label.grid(row=0, column=0, padx=(0, 15))
        
        self.hash_algorithm = tk.StringVar(value="SHA256")
        algorithms = [
            ("MD5", "MD5", self.COLORS['accent_danger']),
            ("SHA1", "SHA1", self.COLORS['accent_warning']),
            ("SHA256", "SHA256", self.COLORS['accent_primary']),
            ("SHA512", "SHA512", self.COLORS['accent_secondary'])
        ]
        
        for i, (text, value, color) in enumerate(algorithms):
            rb = tk.Radiobutton(
                algo_frame,
                text=text,
                variable=self.hash_algorithm,
                value=value,
                bg=self.COLORS['bg_secondary'],
                fg=color,
                selectcolor=self.COLORS['bg_tertiary'],
                activebackground=self.COLORS['bg_secondary'],
                activeforeground=color,
                font=("Segoe UI", 9, "bold"),
                cursor='hand2'
            )
            rb.grid(row=0, column=i+1, padx=10)
        
        # Buttons
        button_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        button_frame.grid(row=2, column=0, pady=(0, 15))
        
        calc_btn = tk.Button(
            button_frame,
            text="⚡ Calculate Hash",
            command=self.calculate_hash,
            bg=self.COLORS['accent_primary'],
            fg='#000000',
            font=("Segoe UI", 10, "bold"),
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#00b8e6'
        )
        calc_btn.grid(row=0, column=0, padx=5)
        
        verify_btn = tk.Button(
            button_frame,
            text="✓ Verify Hash",
            command=self.verify_hash,
            bg=self.COLORS['accent_secondary'],
            fg='#000000',
            font=("Segoe UI", 10, "bold"),
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#00cc70'
        )
        verify_btn.grid(row=0, column=1, padx=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="🗑️ Clear",
            command=self.clear_hash_output,
            bg=self.COLORS['accent_warning'],
            fg='#000000',
            font=("Segoe UI", 10, "bold"),
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#ff9900'
        )
        clear_btn.grid(row=0, column=2, padx=5)
        
        # Add clear button for file path
        clear_path_btn = tk.Button(
            file_frame,
            text="🗑️",
            command=lambda: self.hash_file_path.set(""),
            bg=self.COLORS['accent_danger'],
            fg='#ffffff',
            font=("Segoe UI", 8),
            relief='flat',
            padx=5,
            pady=2,
            cursor='hand2'
        )
        clear_path_btn.grid(row=0, column=3, padx=(0, 0))
        
        # Output area
        output_label_frame = tk.LabelFrame(
            parent,
            text="📊 Hash Output",
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary'],
            font=("Segoe UI", 11, "bold"),
            relief='solid',
            borderwidth=2
        )
        output_label_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        output_label_frame.columnconfigure(0, weight=1)
        output_label_frame.rowconfigure(0, weight=1)
        
        self.hash_output = scrolledtext.ScrolledText(
            output_label_frame,
            height=12,
            wrap=tk.WORD,
            bg=self.COLORS['output_bg'],
            fg=self.COLORS['text_primary'],
            font=("Consolas", 9),
            insertbackground=self.COLORS['accent_primary'],
            relief='flat',
            borderwidth=0
        )
        self.hash_output.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)
        
    def setup_metadata_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(2, weight=1)
        
        # File selection
        file_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        file_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        file_frame.columnconfigure(1, weight=1)
        
        file_label = tk.Label(
            file_frame,
            text="📁 Select File:",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        file_label.grid(row=0, column=0, padx=(0, 10))
        
        self.metadata_file_path = tk.StringVar()
        entry = tk.Entry(
            file_frame,
            textvariable=self.metadata_file_path,
            state="readonly",
            bg=self.COLORS['entry_bg'],
            fg=self.COLORS['accent_danger'],
            font=("Segoe UI", 9),
            relief='solid',
            borderwidth=2,
            insertbackground=self.COLORS['accent_primary']
        )
        entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10), ipady=5)
        
        browse_btn = tk.Button(
            file_frame,
            text="🔍 Browse",
            command=self.browse_metadata_file,
            bg=self.COLORS['button_bg'],
            fg=self.COLORS['text_primary'],
            font=("Segoe UI", 9, "bold"),
            relief='flat',
            padx=15,
            pady=5,
            cursor='hand2',
            activebackground=self.COLORS['button_hover'],
            activeforeground='#000000'
        )
        browse_btn.grid(row=0, column=2)
        self.add_hover_effect(browse_btn, self.COLORS['button_bg'], self.COLORS['button_hover'])
        
        # Tool name label (below file selection)
        tool_name_label = tk.Label(
            file_frame,
            text="📋 Metadata Extractor",
            font=("Segoe UI", 11, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        tool_name_label.grid(row=1, column=0, columnspan=4, pady=(10, 0), sticky=tk.W)
        
        # Buttons
        button_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        button_frame.grid(row=1, column=0, pady=(0, 15))
        
        extract_btn = tk.Button(
            button_frame,
            text="🔬 Extract Metadata",
            command=self.extract_metadata,
            bg=self.COLORS['accent_primary'],
            fg='#000000',
            font=("Segoe UI", 10, "bold"),
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#00b8e6'
        )
        extract_btn.grid(row=0, column=0, padx=5)
        
        export_btn = tk.Button(
            button_frame,
            text="💾 Export Report",
            command=self.export_metadata_report,
            bg=self.COLORS['accent_secondary'],
            fg='#000000',
            font=("Segoe UI", 10, "bold"),
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#00cc70'
        )
        export_btn.grid(row=0, column=1, padx=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="🗑️ Clear",
            command=self.clear_metadata_output,
            bg=self.COLORS['accent_warning'],
            fg='#000000',
            font=("Segoe UI", 10, "bold"),
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#ff9900'
        )
        clear_btn.grid(row=0, column=2, padx=5)
        
        # Add clear button for file path
        clear_path_btn = tk.Button(
            file_frame,
            text="🗑️",
            command=lambda: self.metadata_file_path.set(""),
            bg=self.COLORS['accent_danger'],
            fg='#ffffff',
            font=("Segoe UI", 8),
            relief='flat',
            padx=5,
            pady=2,
            cursor='hand2'
        )
        clear_path_btn.grid(row=0, column=3, padx=(0, 0))
        
        # Output area
        output_label_frame = tk.LabelFrame(
            parent,
            text="📊 Metadata Output",
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary'],
            font=("Segoe UI", 11, "bold"),
            relief='solid',
            borderwidth=2
        )
        output_label_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        output_label_frame.columnconfigure(0, weight=1)
        output_label_frame.rowconfigure(0, weight=1)
        
        self.metadata_output = scrolledtext.ScrolledText(
            output_label_frame,
            height=15,
            wrap=tk.WORD,
            bg=self.COLORS['output_bg'],
            fg=self.COLORS['text_primary'],
            font=("Consolas", 9),
            insertbackground=self.COLORS['accent_primary'],
            relief='flat',
            borderwidth=0
        )
        self.metadata_output.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)
        
    def setup_timeline_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(3, weight=1)
        
        # Directory selection
        dir_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        dir_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        dir_frame.columnconfigure(1, weight=1)
        
        dir_label = tk.Label(
            dir_frame,
            text="📂 Select Directory:",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        dir_label.grid(row=0, column=0, padx=(0, 10))
        
        self.timeline_dir_path = tk.StringVar()
        entry = tk.Entry(
            dir_frame,
            textvariable=self.timeline_dir_path,
            state="readonly",
            bg=self.COLORS['entry_bg'],
            fg=self.COLORS['accent_danger'],
            font=("Segoe UI", 9),
            relief='solid',
            borderwidth=2,
            insertbackground=self.COLORS['accent_primary']
        )
        entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10), ipady=5)
        
        browse_btn = tk.Button(
            dir_frame,
            text="🔍 Browse",
            command=self.browse_timeline_directory,
            bg=self.COLORS['button_bg'],
            fg=self.COLORS['text_primary'],
            font=("Segoe UI", 9, "bold"),
            relief='flat',
            padx=15,
            pady=5,
            cursor='hand2',
            activebackground=self.COLORS['button_hover'],
            activeforeground='#000000'
        )
        browse_btn.grid(row=0, column=2)
        self.add_hover_effect(browse_btn, self.COLORS['button_bg'], self.COLORS['button_hover'])
        
        # Tool name label (below directory selection)
        tool_name_label = tk.Label(
            dir_frame,
            text="📅 Timeline Generator",
            font=("Segoe UI", 11, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        tool_name_label.grid(row=1, column=0, columnspan=4, pady=(10, 0), sticky=tk.W)
        
        # Options
        options_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        options_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        self.include_subdirs = tk.BooleanVar(value=True)
        check_btn = tk.Checkbutton(
            options_frame,
            text="📁 Include Subdirectories",
            variable=self.include_subdirs,
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_danger'],
            selectcolor=self.COLORS['bg_tertiary'],
            activebackground=self.COLORS['bg_secondary'],
            activeforeground=self.COLORS['accent_secondary'],
            font=("Segoe UI", 9, "bold"),
            cursor='hand2'
        )
        check_btn.grid(row=0, column=0, padx=5)
        
        sort_label = tk.Label(
            options_frame,
            text="🔀 Sort by:",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        sort_label.grid(row=0, column=1, padx=(20, 10))
        
        self.sort_by = tk.StringVar(value="modified")
        sort_options = [
            ("Modified", "modified", self.COLORS['accent_warning']),
            ("Accessed", "accessed", self.COLORS['accent_primary']),
            ("Created", "created", self.COLORS['accent_secondary'])
        ]
        
        for i, (text, value, color) in enumerate(sort_options):
            rb = tk.Radiobutton(
                options_frame,
                text=text,
                variable=self.sort_by,
                value=value,
                bg=self.COLORS['bg_secondary'],
                fg=color,
                selectcolor=self.COLORS['bg_tertiary'],
                activebackground=self.COLORS['bg_secondary'],
                activeforeground=color,
                font=("Segoe UI", 9, "bold"),
                cursor='hand2'
            )
            rb.grid(row=0, column=i+2, padx=8)
        
        # Buttons
        button_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        button_frame.grid(row=2, column=0, pady=(0, 15))
        
        generate_btn = tk.Button(
            button_frame,
            text="⚡ Generate Timeline",
            command=self.generate_timeline,
            bg=self.COLORS['accent_primary'],
            fg='#000000',
            font=("Segoe UI", 10, "bold"),
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#00b8e6'
        )
        generate_btn.grid(row=0, column=0, padx=5)
        
        export_btn = tk.Button(
            button_frame,
            text="💾 Export Timeline",
            command=self.export_timeline,
            bg=self.COLORS['accent_secondary'],
            fg='#000000',
            font=("Segoe UI", 10, "bold"),
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#00cc70'
        )
        export_btn.grid(row=0, column=1, padx=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="🗑️ Clear",
            command=self.clear_timeline_output,
            bg=self.COLORS['accent_warning'],
            fg='#000000',
            font=("Segoe UI", 10, "bold"),
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#ff9900'
        )
        clear_btn.grid(row=0, column=2, padx=5)
        
        # Add clear button for directory path
        clear_path_btn = tk.Button(
            dir_frame,
            text="🗑️",
            command=lambda: self.timeline_dir_path.set(""),
            bg=self.COLORS['accent_danger'],
            fg='#ffffff',
            font=("Segoe UI", 8),
            relief='flat',
            padx=5,
            pady=2,
            cursor='hand2'
        )
        clear_path_btn.grid(row=0, column=3, padx=(0, 0))
        
        # Output area
        output_label_frame = tk.LabelFrame(
            parent,
            text="📊 Timeline Output",
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary'],
            font=("Segoe UI", 11, "bold"),
            relief='solid',
            borderwidth=2
        )
        output_label_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        output_label_frame.columnconfigure(0, weight=1)
        output_label_frame.rowconfigure(0, weight=1)
        
        self.timeline_output = scrolledtext.ScrolledText(
            output_label_frame,
            height=12,
            wrap=tk.WORD,
            bg=self.COLORS['output_bg'],
            fg=self.COLORS['text_primary'],
            font=("Consolas", 9),
            insertbackground=self.COLORS['accent_primary'],
            relief='flat',
            borderwidth=0
        )
        self.timeline_output.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)
        
    def add_hover_effect(self, widget, normal_color, hover_color):
        """Add hover effect to a button."""
        def on_enter(e):
            widget.config(bg=hover_color)
        def on_leave(e):
            widget.config(bg=normal_color)
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)
    
    # New Tab Setup Methods - File Analysis Tools
    def setup_filetype_tab(self, parent):
        """Setup File Type Identifier tab."""
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(2, weight=1)
        
        file_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        file_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        file_frame.columnconfigure(1, weight=1)
        
        tk.Label(file_frame, text="📁 Select File:", font=("Segoe UI", 10, "bold"),
                bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, padx=(0, 10))
        
        self.filetype_path = tk.StringVar()
        tk.Entry(file_frame, textvariable=self.filetype_path, state="readonly",
                bg=self.COLORS['entry_bg'], fg=self.COLORS['accent_danger'],
                font=("Segoe UI", 9), relief='solid', borderwidth=2).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10), ipady=5)
        
        btn = tk.Button(file_frame, text="🔍 Browse", command=lambda: self.filetype_path.set(filedialog.askopenfilename() or self.filetype_path.get()),
                       bg=self.COLORS['button_bg'], fg=self.COLORS['text_primary'], font=("Segoe UI", 9, "bold"),
                       relief='flat', padx=15, pady=5, cursor='hand2')
        btn.grid(row=0, column=2)
        self.add_hover_effect(btn, self.COLORS['button_bg'], self.COLORS['button_hover'])
        
        # Tool name label (below file selection)
        tool_name_label = tk.Label(
            file_frame,
            text="🔍 File Type Identifier",
            font=("Segoe UI", 11, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        tool_name_label.grid(row=1, column=0, columnspan=4, pady=(10, 0), sticky=tk.W)
        
        btn_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame.grid(row=1, column=0, pady=(0, 15))
        
        analyze_btn = tk.Button(btn_frame, text="🔬 Identify", command=self.identify_filetype,
                               bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"),
                               relief='flat', padx=20, pady=10, cursor='hand2')
        analyze_btn.grid(row=0, column=0, padx=5)
        
        clear_btn = tk.Button(btn_frame, text="🗑️ Clear", command=lambda: self.filetype_output.delete(1.0, tk.END),
                             bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"),
                             relief='flat', padx=20, pady=10, cursor='hand2')
        clear_btn.grid(row=0, column=1, padx=5)
        
        clear_path_btn = tk.Button(file_frame, text="🗑️", command=lambda: self.filetype_path.set(""),
                                  bg=self.COLORS['accent_danger'], fg='#ffffff', font=("Segoe UI", 8),
                                  relief='flat', padx=5, pady=2, cursor='hand2')
        clear_path_btn.grid(row=0, column=3, padx=(0, 0))
        
        self.filetype_output = scrolledtext.ScrolledText(
            tk.LabelFrame(parent, text="📊 Results", bg=self.COLORS['bg_secondary'],
                         fg=self.COLORS['accent_primary'], font=("Segoe UI", 11, "bold"),
                         relief='solid', borderwidth=2),
            height=15, wrap=tk.WORD, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'],
            font=("Consolas", 9), insertbackground=self.COLORS['accent_primary'], relief='flat', borderwidth=0
        )
        self.filetype_output.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)
        parent.rowconfigure(2, weight=1)
    
    def identify_filetype(self):
        """Identify file type."""
        file_path = self.filetype_path.get()
        if not file_path or not os.path.exists(file_path):
            messagebox.showerror("Error", "Please select a valid file.")
            return
        try:
            result = self.file_type_identifier.identify(file_path)
            output = f"╔══════════════════════════════════════════════════════════╗\n"
            output += f"║ 🔍 FILE TYPE IDENTIFICATION                               ║\n"
            output += f"╠══════════════════════════════════════════════════════════╣\n"
            for key, value in result.items():
                output += f"║ {str(key):<20}: {str(value):<27} ║\n"
            output += f"╚══════════════════════════════════════════════════════════╝\n\n"
            self.filetype_output.insert(tk.END, output)
            self.filetype_output.see(tk.END)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    # Simplified setup methods for remaining tabs (following same pattern)
    def setup_compare_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(3, weight=1)
        tk.Label(parent, text="📁 File 1:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.compare_file1 = tk.StringVar()
        tk.Entry(parent, textvariable=self.compare_file1, state="readonly", bg=self.COLORS['entry_bg'], fg=self.COLORS['accent_danger'], font=("Segoe UI", 9)).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        tk.Button(parent, text="Browse", command=lambda: self.compare_file1.set(filedialog.askopenfilename() or ""), bg=self.COLORS['button_bg'], fg=self.COLORS['text_primary']).grid(row=0, column=2, padx=5)
        tk.Label(parent, text="📁 File 2:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=1, column=0, sticky=tk.W, pady=5)
        # Tool name label (below file selection)
        tool_name_label = tk.Label(parent, text="⚖️ File Comparator", font=("Segoe UI", 11, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=2, column=0, columnspan=4, pady=(5, 0), sticky=tk.W)
        self.compare_file2 = tk.StringVar()
        tk.Entry(parent, textvariable=self.compare_file2, state="readonly", bg=self.COLORS['entry_bg'], fg=self.COLORS['accent_danger'], font=("Segoe UI", 9)).grid(row=1, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        tk.Button(parent, text="Browse", command=lambda: self.compare_file2.set(filedialog.askopenfilename() or ""), bg=self.COLORS['button_bg'], fg=self.COLORS['text_primary']).grid(row=1, column=2, padx=5)
        btn_frame2 = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame2.grid(row=3, column=0, columnspan=3, pady=10)
        tk.Button(btn_frame2, text="⚖️ Compare", command=self.compare_files, bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame2, text="🗑️ Clear", command=lambda: self.compare_output.delete(1.0, tk.END), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=1, padx=5)
        tk.Button(parent, text="🗑️", command=lambda: self.compare_file1.set(""), bg=self.COLORS['accent_danger'], fg='#ffffff', font=("Segoe UI", 8), relief='flat', padx=5, pady=2).grid(row=0, column=3, padx=2)
        tk.Button(parent, text="🗑️", command=lambda: self.compare_file2.set(""), bg=self.COLORS['accent_danger'], fg='#ffffff', font=("Segoe UI", 8), relief='flat', padx=5, pady=2).grid(row=1, column=3, padx=2)
        self.compare_output = scrolledtext.ScrolledText(parent, height=15, wrap=tk.WORD, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
        self.compare_output.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(4, weight=1)
        parent.columnconfigure(1, weight=1)
    
    def compare_files(self):
        f1, f2 = self.compare_file1.get(), self.compare_file2.get()
        if not f1 or not f2 or not os.path.exists(f1) or not os.path.exists(f2):
            messagebox.showerror("Error", "Please select two valid files.")
            return
        try:
            result = self.file_comparator.compare(f1, f2)
            output = f"╔══════════════════════════════════════════════════════════╗\n║ ⚖️ FILE COMPARISON RESULT                              ║\n╠══════════════════════════════════════════════════════════╣\n"
            for key, value in result.items():
                if key not in ['file1', 'file2', 'differences']:
                    output += f"║ {str(key):<20}: {str(value):<27} ║\n"
            output += f"╚══════════════════════════════════════════════════════════╝\n\n"
            self.compare_output.insert(tk.END, output)
            self.compare_output.see(tk.END)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    # Continue with other tabs using similar simplified pattern...
    # Due to length constraints, I'll create a comprehensive helper file
    def setup_search_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(3, weight=1)
        tk.Label(parent, text="📁 File/Dir:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.search_path = tk.StringVar()
        tk.Entry(parent, textvariable=self.search_path, state="readonly", bg=self.COLORS['entry_bg'], fg=self.COLORS['accent_danger']).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        tk.Button(parent, text="Browse", command=lambda: self.search_path.set(filedialog.askopenfilename() or filedialog.askdirectory() or ""), bg=self.COLORS['button_bg'], fg=self.COLORS['text_primary']).grid(row=0, column=2, padx=5)
        # Tool name label (below file selection)
        tool_name_label = tk.Label(parent, text="🔎 String Searcher", font=("Segoe UI", 11, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=1, column=0, columnspan=4, pady=(5, 0), sticky=tk.W)
        tk.Label(parent, text="🔎 Pattern:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.search_pattern = tk.StringVar()
        tk.Entry(parent, textvariable=self.search_pattern, bg=self.COLORS['entry_bg'], fg=self.COLORS['text_primary']).grid(row=2, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        btn_frame_search = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame_search.grid(row=3, column=0, columnspan=3, pady=10)
        tk.Button(btn_frame_search, text="🔎 Search", command=self.search_strings, bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame_search, text="🗑️ Clear", command=lambda: self.search_output.delete(1.0, tk.END), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=1, padx=5)
        tk.Button(parent, text="🗑️", command=lambda: self.search_path.set(""), bg=self.COLORS['accent_danger'], fg='#ffffff', font=("Segoe UI", 8), relief='flat', padx=5, pady=2).grid(row=0, column=3, padx=2)
        self.search_output = scrolledtext.ScrolledText(parent, height=15, wrap=tk.WORD, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
        self.search_output.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(4, weight=1)
        parent.columnconfigure(1, weight=1)
    
    def search_strings(self):
        path, pattern = self.search_path.get(), self.search_pattern.get()
        if not path or not pattern:
            messagebox.showerror("Error", "Please provide file/directory and pattern.")
            return
        try:
            results = self.string_searcher.search(path, pattern)
            output = f"╔══════════════════════════════════════════════════════════╗\n║ 🔎 STRING SEARCH RESULTS                               ║\n╠══════════════════════════════════════════════════════════╣\n"
            for r in results[:100]:
                output += f"║ {str(r):<58} ║\n"
            output += f"╚══════════════════════════════════════════════════════════╝\n\n"
            self.search_output.insert(tk.END, output)
            self.search_output.see(tk.END)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    # Adding remaining essential tab setups (simplified versions)
    def setup_hex_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(2, weight=1)
        tk.Label(parent, text="📁 File:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.hex_viewer_path = tk.StringVar()
        tk.Entry(parent, textvariable=self.hex_viewer_path, state="readonly", bg=self.COLORS['entry_bg'], fg=self.COLORS['accent_danger']).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        tk.Button(parent, text="Browse", command=lambda: self.hex_viewer_path.set(filedialog.askopenfilename() or ""), bg=self.COLORS['button_bg'], fg=self.COLORS['text_primary']).grid(row=0, column=2, padx=5)
        # Tool name label (below file selection)
        tool_name_label = tk.Label(parent, text="🔢 Hex Viewer", font=("Segoe UI", 11, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=1, column=0, columnspan=4, pady=(5, 0), sticky=tk.W)
        btn_frame_hex = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame_hex.grid(row=2, column=0, columnspan=4, pady=10)
        tk.Button(btn_frame_hex, text="🔢 View Hex", command=self.view_hex, bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame_hex, text="🗑️ Clear", command=lambda: self.hex_viewer_output.delete(1.0, tk.END), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=1, padx=5)
        tk.Button(parent, text="🗑️", command=lambda: self.hex_viewer_path.set(""), bg=self.COLORS['accent_danger'], fg='#ffffff', font=("Segoe UI", 8), relief='flat', padx=5, pady=2).grid(row=0, column=3, padx=2)
        self.hex_viewer_output = scrolledtext.ScrolledText(parent, height=15, wrap=tk.WORD, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
        self.hex_viewer_output.grid(row=3, column=0, columnspan=4, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(3, weight=1)
        parent.columnconfigure(1, weight=1)
    
    def view_hex(self):
        file_path = self.hex_viewer_path.get()
        if not file_path or not os.path.exists(file_path):
            messagebox.showerror("Error", "Please select a valid file.")
            return
        try:
            result = self.hex_viewer.view(file_path)
            output = f"╔══════════════════════════════════════════════════════════╗\n║ 🔢 HEX VIEWER                                          ║\n╠══════════════════════════════════════════════════════════╣\n"
            for line in result.get('lines', []):
                output += f"║ {line['offset']:08X}  {line['hex']:<48}  {line['ascii']:<16} ║\n"
            output += f"╚══════════════════════════════════════════════════════════╝\n\n"
            self.hex_viewer_output.delete(1.0, tk.END)
            self.hex_viewer_output.insert(1.0, output)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def setup_encode_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        tk.Label(parent, text="📝 Text:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.encode_text = scrolledtext.ScrolledText(parent, height=5, bg=self.COLORS['entry_bg'], fg=self.COLORS['text_primary'])
        self.encode_text.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        # Tool name label (below text input)
        tool_name_label = tk.Label(parent, text="🔤 Encoder/Decoder", font=("Segoe UI", 11, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=1, column=1, padx=(10, 0), sticky=tk.W)
        btn_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame.grid(row=2, column=0, pady=10)
        for i, (name, func) in enumerate([("Base64", lambda: self.encoder_decoder.encode_base64(self.encode_text.get(1.0, tk.END))), ("Hex", lambda: self.encoder_decoder.encode_hex(self.encode_text.get(1.0, tk.END)))]):
            tk.Button(btn_frame, text=name, command=lambda f=func: self._show_result(f()), bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 9, "bold"), relief='flat', padx=15, pady=5).grid(row=0, column=i, padx=5)
        tk.Button(btn_frame, text="🗑️ Clear", command=lambda: (self.encode_text.delete(1.0, tk.END), self.encode_output.delete(1.0, tk.END)), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 9, "bold"), relief='flat', padx=15, pady=5).grid(row=0, column=2, padx=5)
        self.encode_output = scrolledtext.ScrolledText(parent, height=10, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
        self.encode_output.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(3, weight=1)
        parent.columnconfigure(0, weight=1)
    
    def _show_result(self, result):
        self.encode_output.delete(1.0, tk.END)
        self.encode_output.insert(1.0, str(result))
    
    def _get_file_path(self, var_name):
        var = getattr(self, var_name + "_path", None)
        return var.get() if var else ""
    
    def _create_simple_tab(self, parent, title, var_prefix, btn_text, command):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(2, weight=1)
        tk.Label(parent, text=f"📁 File:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, sticky=tk.W, pady=5)
        var = tk.StringVar()
        setattr(self, var_prefix + "_path", var)
        tk.Entry(parent, textvariable=var, state="readonly", bg=self.COLORS['entry_bg'], fg=self.COLORS['accent_danger'], font=("Segoe UI", 9)).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        tk.Button(parent, text="Browse", command=lambda: var.set(filedialog.askopenfilename() or ""), bg=self.COLORS['button_bg'], fg=self.COLORS['text_primary']).grid(row=0, column=2, padx=5)
        tk.Button(parent, text="🗑️", command=lambda: var.set(""), bg=self.COLORS['accent_danger'], fg='#ffffff', font=("Segoe UI", 8), relief='flat', padx=5, pady=2).grid(row=0, column=3, padx=2)
        # Tool name label (below file selection)
        tool_name_label = tk.Label(parent, text=title, font=("Segoe UI", 11, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=1, column=0, columnspan=4, pady=(5, 0), sticky=tk.W)
        btn_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame.grid(row=2, column=0, columnspan=4, pady=10)
        tk.Button(btn_frame, text=btn_text, command=command, bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=0, padx=5)
        output = getattr(self, var_prefix + "_output", None)
        if not output:
            output = scrolledtext.ScrolledText(parent, height=15, wrap=tk.WORD, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
            setattr(self, var_prefix + "_output", output)
        clear_btn = tk.Button(btn_frame, text="🗑️ Clear", command=lambda: output.delete(1.0, tk.END), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10)
        clear_btn.grid(row=0, column=1, padx=5)
        output.grid(row=3, column=0, columnspan=4, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(3, weight=1)
        parent.columnconfigure(1, weight=1)
    
    # Quick setup methods for remaining tabs
    def setup_log_tab(self, parent): self._create_simple_tab(parent, "📝 Log Analyzer", "log", "Analyze", lambda: self._analyze_and_show(self.log_analyzer.analyze(self._get_file_path("log")), self.log_output))
    def setup_browser_tab(self, parent): 
        parent.columnconfigure(0, weight=1)
        # Tool name label
        tool_name_label = tk.Label(parent, text="🌐 Browser History Analyzer", font=("Segoe UI", 12, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, pady=(0, 5), sticky=tk.W)
        btn_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame.grid(row=1, column=0, pady=10)
        tk.Button(btn_frame, text="Chrome", command=lambda: self._analyze_and_show(self.browser_history_analyzer.analyze_chrome(), self.browser_output), bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Firefox", command=lambda: self._analyze_and_show(self.browser_history_analyzer.analyze_firefox(), self.browser_output), bg=self.COLORS['accent_secondary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="🗑️ Clear", command=lambda: self.browser_output.delete(1.0, tk.END), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=2, padx=5)
        self.browser_output = scrolledtext.ScrolledText(parent, height=15, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
        self.browser_output.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(2, weight=1)
    def setup_email_tab(self, parent): self._create_simple_tab(parent, "📧 Email Analyzer", "email", "Analyze", lambda: self._analyze_and_show(self.email_analyzer.analyze(self._get_file_path("email")), self.email_output))
    def setup_imgforensics_tab(self, parent): self._create_simple_tab(parent, "🖼️ Image Forensics", "imgforensics", "Analyze", lambda: self._analyze_and_show(self.image_forensics.analyze(self._get_file_path("imgforensics")), self.imgforensics_output))
    def setup_stego_tab(self, parent): self._create_simple_tab(parent, "🔐 Steganography", "stego", "Detect", lambda: self._analyze_and_show(self.steganography_detector.detect(self._get_file_path("stego")), self.stego_output))
    def setup_qr_tab(self, parent): self._create_simple_tab(parent, "📱 QR Scanner", "qr", "Scan", lambda: self._analyze_and_show(self.qr_code_scanner.scan(self._get_file_path("qr")), self.qr_output))
    def setup_hashanalyzer_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        tk.Label(parent, text="🔑 Hash:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.hashanalyzer_hash = tk.StringVar()
        tk.Entry(parent, textvariable=self.hashanalyzer_hash, bg=self.COLORS['entry_bg'], fg=self.COLORS['accent_danger']).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        # Tool name label (below hash input)
        tool_name_label = tk.Label(parent, text="🔑 Password Hash Analyzer", font=("Segoe UI", 11, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=1, column=0, columnspan=4, pady=(5, 0), sticky=tk.W)
        btn_frame_hashid = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame_hashid.grid(row=2, column=0, columnspan=4, pady=10)
        tk.Button(btn_frame_hashid, text="Identify", command=lambda: self._analyze_and_show(self.password_hash_analyzer.identify(self.hashanalyzer_hash.get()), self.hashanalyzer_output), bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame_hashid, text="🗑️ Clear", command=lambda: (self.hashanalyzer_output.delete(1.0, tk.END), self.hashanalyzer_hash.set("")), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=1, padx=5)
        self.hashanalyzer_output = scrolledtext.ScrolledText(parent, height=15, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
        self.hashanalyzer_output.grid(row=3, column=0, columnspan=4, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(3, weight=1)
        parent.columnconfigure(1, weight=1)
    def setup_encryption_tab(self, parent): self._create_simple_tab(parent, "🔒 Encryption", "encryption", "Detect", lambda: self._analyze_and_show(self.encryption_detector.detect(self._get_file_path("encryption")), self.encryption_output))
    def setup_registry_tab(self, parent): self._create_simple_tab(parent, "📋 Registry", "registry", "Analyze", lambda: self._analyze_and_show(self.registry_analyzer.analyze(self._get_file_path("registry")), self.registry_output))
    def setup_usb_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        # Tool name label
        tool_name_label = tk.Label(parent, text="💾 USB History Analyzer", font=("Segoe UI", 12, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, pady=(0, 5), sticky=tk.W)
        btn_frame = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame.grid(row=1, column=0, pady=10)
        tk.Button(btn_frame, text="Windows", command=lambda: self._analyze_and_show(self.usb_history_analyzer.analyze_windows(), self.usb_output), bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Linux", command=lambda: self._analyze_and_show(self.usb_history_analyzer.analyze_linux(), self.usb_output), bg=self.COLORS['accent_secondary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="🗑️ Clear", command=lambda: self.usb_output.delete(1.0, tk.END), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=2, padx=5)
        self.usb_output = scrolledtext.ScrolledText(parent, height=15, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
        self.usb_output.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(2, weight=1)
    def setup_process_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        # Tool name label
        tool_name_label = tk.Label(parent, text="⚙️ Process Analyzer", font=("Segoe UI", 12, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, pady=(0, 5), sticky=tk.W)
        btn_frame_process = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame_process.grid(row=1, column=0, pady=10)
        tk.Button(btn_frame_process, text="⚙️ Analyze Processes", command=lambda: self._analyze_and_show(self.process_analyzer.analyze(), self.process_output), bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame_process, text="🗑️ Clear", command=lambda: self.process_output.delete(1.0, tk.END), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=1, padx=5)
        self.process_output = scrolledtext.ScrolledText(parent, height=15, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
        self.process_output.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(2, weight=1)
    def setup_packet_tab(self, parent): self._create_simple_tab(parent, "📡 Packet Analyzer", "packet", "Analyze", lambda: self._analyze_and_show(self.packet_analyzer.analyze(self._get_file_path("packet")), self.packet_output))
    def setup_carver_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        tk.Label(parent, text="📁 Disk Image:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.carver_path = tk.StringVar()
        tk.Entry(parent, textvariable=self.carver_path, state="readonly", bg=self.COLORS['entry_bg'], fg=self.COLORS['accent_danger']).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        tk.Button(parent, text="Browse", command=lambda: self.carver_path.set(filedialog.askopenfilename() or ""), bg=self.COLORS['button_bg'], fg=self.COLORS['text_primary']).grid(row=0, column=2, padx=5)
        # Tool name label (below file selection)
        tool_name_label = tk.Label(parent, text="🗡️ File Carver", font=("Segoe UI", 11, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=1, column=0, columnspan=4, pady=(5, 0), sticky=tk.W)
        tk.Label(parent, text="File Type:", font=("Segoe UI", 10, "bold"), bg=self.COLORS['bg_secondary'], fg=self.COLORS['accent_primary']).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.carver_type = tk.StringVar(value="JPEG")
        tk.OptionMenu(parent, self.carver_type, "JPEG", "PNG", "PDF", "ZIP").grid(row=2, column=1, sticky=tk.W, padx=5)
        btn_frame_carver = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        btn_frame_carver.grid(row=3, column=0, columnspan=4, pady=10)
        tk.Button(btn_frame_carver, text="🗡️ Carve", command=lambda: self._analyze_and_show(self.file_carver.carve(self.carver_path.get(), self.carver_type.get()), self.carver_output), bg=self.COLORS['accent_primary'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame_carver, text="🗑️ Clear", command=lambda: self.carver_output.delete(1.0, tk.END), bg=self.COLORS['accent_warning'], fg='#000000', font=("Segoe UI", 10, "bold"), relief='flat', padx=20, pady=10).grid(row=0, column=1, padx=5)
        tk.Button(parent, text="🗑️", command=lambda: self.carver_path.set(""), bg=self.COLORS['accent_danger'], fg='#ffffff', font=("Segoe UI", 8), relief='flat', padx=5, pady=2).grid(row=0, column=3, padx=2)
        self.carver_output = scrolledtext.ScrolledText(parent, height=15, bg=self.COLORS['output_bg'], fg=self.COLORS['text_primary'], font=("Consolas", 9))
        self.carver_output.grid(row=4, column=0, columnspan=4, sticky=(tk.W, tk.E, tk.N, tk.S))
        parent.rowconfigure(4, weight=1)
        parent.columnconfigure(1, weight=1)
    def setup_memory_tab(self, parent): self._create_simple_tab(parent, "🧠 Memory Dump", "memory", "Analyze", lambda: self._analyze_and_show(self.memory_dump_analyzer.analyze(self._get_file_path("memory")), self.memory_output))
    def setup_disk_tab(self, parent): self._create_simple_tab(parent, "💿 Disk Image", "disk", "Analyze", lambda: self._analyze_and_show(self.disk_image_analyzer.analyze(self._get_file_path("disk")), self.disk_output))
    def setup_recovery_tab(self, parent): self._create_simple_tab(parent, "♻️ File Recovery", "recovery", "Scan", lambda: self._analyze_and_show(self.file_recovery.scan(self._get_file_path("recovery")), self.recovery_output))
    
    def _analyze_and_show(self, result, output_widget):
        """Helper to analyze and display results."""
        if output_widget:
            output_widget.delete(1.0, tk.END)
            output = f"╔══════════════════════════════════════════════════════════╗\n║ 📊 ANALYSIS RESULT                                     ║\n╠══════════════════════════════════════════════════════════╣\n"
            if isinstance(result, dict):
                for key, value in result.items():
                    if not isinstance(value, (list, dict)):
                        output += f"║ {str(key):<20}: {str(value):<27} ║\n"
            else:
                output += f"║ {str(result):<58} ║\n"
            output += f"╚══════════════════════════════════════════════════════════╝\n\n"
            output_widget.insert(1.0, output)
        
    def setup_status_bar(self, parent):
        """Setup status bar showing current tool name."""
        status_frame = tk.Frame(parent, bg=self.COLORS['bg_tertiary'], height=30)
        status_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        status_frame.columnconfigure(0, weight=1)
        status_frame.grid_propagate(False)
        
        self.status_label = tk.Label(
            status_frame,
            text="🔍 Digital Forensics Tool - Select a tool from the tabs above",
            font=("Segoe UI", 9, "italic"),
            bg=self.COLORS['bg_tertiary'],
            fg=self.COLORS['accent_danger'],
            anchor='w',
            padx=10
        )
        self.status_label.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        # Store tool descriptions
        self.tool_descriptions = {
            "Hash": "🔐 Hash Calculator - Calculate and verify file hashes (MD5, SHA1, SHA256, SHA512)",
            "Metadata": "📋 Metadata Extractor - Extract metadata from images, documents, and executables",
            "Timeline": "📅 Timeline Generator - Generate timelines of file access and modification events",
            "File Type": "🔍 File Type Identifier - Identify file types by magic numbers and headers",
            "Compare": "⚖️ File Comparator - Compare two files byte-by-byte for differences",
            "Search": "🔎 String Searcher - Search for strings, patterns, emails, URLs, and IPs in files",
            "Hex View": "🔢 Hex Viewer - View and analyze files in hexadecimal format",
            "Encode": "🔤 Encoder/Decoder - Encode/decode Base64, Hex, URL, and HTML formats",
            "Logs": "📝 Log Analyzer - Parse and analyze log files for errors, warnings, and patterns",
            "Browser": "🌐 Browser History Analyzer - Extract and analyze Chrome and Firefox history",
            "Email": "📧 Email Analyzer - Parse email files and extract headers, body, and attachments",
            "Image": "🖼️ Image Forensics - Advanced image analysis with EXIF, GPS, and manipulation detection",
            "Stego": "🔐 Steganography Detector - Detect hidden data in images using LSB analysis",
            "QR Code": "📱 QR Code Scanner - Scan and extract QR codes and barcodes from images",
            "Hash ID": "🔑 Password Hash Analyzer - Identify password hash types and attempt cracking",
            "Encrypt": "🔒 Encryption Detector - Detect encrypted files and identify encryption types",
            "Registry": "📋 Registry Analyzer - Analyze Windows Registry files and keys",
            "USB": "💾 USB History Analyzer - Analyze USB device connection history",
            "Process": "⚙️ Process Analyzer - Analyze running system processes and services",
            "Packets": "📡 Packet Analyzer - Analyze network packet capture (PCAP) files",
            "Carver": "🗡️ File Carver - Recover deleted files from disk images",
            "Memory": "🧠 Memory Dump Analyzer - Analyze memory dump files",
            "Disk": "💿 Disk Image Analyzer - Analyze disk image files (DD, E01)",
            "Recovery": "♻️ File Recovery - Scan for recoverable files"
        }
        
        # Bind notebook tab change event
        if hasattr(self, 'notebook'):
            self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)
    
    def on_tab_changed(self, event):
        """Update status bar when tab changes."""
        notebook = event.widget
        try:
            selected_tab = notebook.tab(notebook.select(), "text")
            # Remove emoji for lookup
            tab_key = selected_tab.split(" ", 1)[-1] if " " in selected_tab else selected_tab
            description = self.tool_descriptions.get(tab_key, f"🔍 {selected_tab} - Digital Forensics Tool")
            self.status_label.config(text=description)
        except:
            pass
    
    def setup_footer(self, parent):
        footer_frame = tk.Frame(parent, bg=self.COLORS['bg_primary'])
        footer_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(15, 0))
        footer_frame.columnconfigure(0, weight=1)
        
        # Separator
        separator = tk.Frame(footer_frame, bg=self.COLORS['accent_primary'], height=2)
        separator.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Author info
        author_label = tk.Label(
            footer_frame,
            text="👨‍💻 Developed by: Himanshu Kumar",
            font=("Segoe UI", 12, "bold"),
            bg=self.COLORS['bg_primary'],
            fg=self.COLORS['accent_primary']
        )
        author_label.grid(row=1, column=0, pady=(0, 10))
        
        # Social links
        links_frame = tk.Frame(footer_frame, bg=self.COLORS['bg_primary'])
        links_frame.grid(row=2, column=0)
        
        links = [
            ("🔐 TryHackMe", "https://tryhackme.com/p/smartdevil.in.ac", self.COLORS['accent_primary']),
            ("💼 LinkedIn", "https://www.linkedin.com/in/himanshu-kumar-777a50292/", self.COLORS['accent_secondary']),
            ("🐙 GitHub", "https://github.com/devil136-star", self.COLORS['text_primary']),
            ("📷 Instagram", "https://www.instagram.com/devil.ac.in/", self.COLORS['accent_danger'])
        ]
        
        for i, (label, url, color) in enumerate(links):
            link_label = tk.Label(
                links_frame,
                text=label,
                fg=color,
                bg=self.COLORS['bg_primary'],
                font=("Segoe UI", 10, "bold", "underline"),
                cursor="hand2"
            )
            link_label.grid(row=0, column=i, padx=15)
            link_label.bind("<Button-1>", lambda e, u=url: self.open_url(u))
            link_label.bind("<Enter>", lambda e, w=link_label, c=color: w.config(fg=self.COLORS['accent_primary']))
            link_label.bind("<Leave>", lambda e, w=link_label, c=color: w.config(fg=c))
        
    def open_url(self, url):
        webbrowser.open(url)
        
    # Hash Calculator Methods
    def browse_hash_file(self):
        filename = filedialog.askopenfilename(
            title="Select File for Hash Calculation"
        )
        if filename:
            self.hash_file_path.set(filename)
            
    def calculate_hash(self):
        file_path = self.hash_file_path.get()
        if not file_path or not os.path.exists(file_path):
            messagebox.showerror("Error", "Please select a valid file.")
            return
            
        algorithm = self.hash_algorithm.get()
        try:
            hash_value = self.hash_calculator.calculate(file_path, algorithm)
            file_name = os.path.basename(file_path)
            
            output = f"╔══════════════════════════════════════════════════════════╗\n"
            output += f"║ 🔐 HASH CALCULATION RESULT                                ║\n"
            output += f"╠══════════════════════════════════════════════════════════╣\n"
            output += f"║ File: {file_name:<47} ║\n"
            output += f"║ Path: {file_path[:50]:<47} ║\n" if len(file_path) <= 50 else f"║ Path: {file_path[:47]}... ║\n"
            output += f"║ Algorithm: {algorithm:<45} ║\n"
            output += f"║ Hash: {hash_value:<49} ║\n"
            output += f"╚══════════════════════════════════════════════════════════╝\n\n"
            
            self.hash_output.insert(tk.END, output)
            self.hash_output.see(tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to calculate hash: {str(e)}")
            
    def verify_hash(self):
        file_path = self.hash_file_path.get()
        if not file_path or not os.path.exists(file_path):
            messagebox.showerror("Error", "Please select a valid file.")
            return
            
        algorithm = self.hash_algorithm.get()
        expected_hash = simpledialog.askstring(
            "Verify Hash", 
            f"Enter the expected {algorithm} hash:"
        )
        
        if not expected_hash:
            return
            
        try:
            calculated_hash = self.hash_calculator.calculate(file_path, algorithm)
            expected_hash = expected_hash.strip().upper()
            calculated_hash = calculated_hash.upper()
            
            match = expected_hash == calculated_hash
            file_name = os.path.basename(file_path)
            
            status_icon = "✓" if match else "✗"
            status_text = "MATCH" if match else "NO MATCH"
            status_color = "SUCCESS" if match else "FAILED"
            
            output = f"╔══════════════════════════════════════════════════════════╗\n"
            output += f"║ 🔍 HASH VERIFICATION RESULT                              ║\n"
            output += f"╠══════════════════════════════════════════════════════════╣\n"
            output += f"║ File: {file_name:<47} ║\n"
            output += f"║ Algorithm: {algorithm:<45} ║\n"
            output += f"║ Expected Hash: {expected_hash[:40]:<40} ║\n" if len(expected_hash) <= 40 else f"║ Expected Hash: {expected_hash[:37]}... ║\n"
            output += f"║ Calculated Hash: {calculated_hash[:38]:<38} ║\n" if len(calculated_hash) <= 40 else f"║ Calculated Hash: {calculated_hash[:35]}... ║\n"
            output += f"║ Verification: {status_icon} {status_text:<44} ║\n"
            output += f"║ Status: {status_color:<48} ║\n"
            output += f"╚══════════════════════════════════════════════════════════╝\n\n"
            
            self.hash_output.insert(tk.END, output)
            self.hash_output.see(tk.END)
            
            if match:
                messagebox.showinfo("Verification", "Hash verification successful!")
            else:
                messagebox.showwarning("Verification", "Hash verification failed!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to verify hash: {str(e)}")
            
    def clear_hash_output(self):
        self.hash_output.delete(1.0, tk.END)
        
    # Metadata Extractor Methods
    def browse_metadata_file(self):
        filename = filedialog.askopenfilename(
            title="Select File for Metadata Extraction",
            filetypes=[
                ("All Files", "*.*"),
                ("Images", "*.jpg *.jpeg *.png *.gif *.bmp *.tiff"),
                ("Documents", "*.pdf *.doc *.docx *.xls *.xlsx"),
                ("Executables", "*.exe *.dll *.so *.bin")
            ]
        )
        if filename:
            self.metadata_file_path.set(filename)
            
    def extract_metadata(self):
        file_path = self.metadata_file_path.get()
        if not file_path or not os.path.exists(file_path):
            messagebox.showerror("Error", "Please select a valid file.")
            return
            
        try:
            metadata = self.metadata_extractor.extract(file_path)
            
            output = f"╔══════════════════════════════════════════════════════════╗\n"
            output += f"║ 📋 METADATA EXTRACTION REPORT                           ║\n"
            output += f"╠══════════════════════════════════════════════════════════╣\n"
            output += f"║ File: {os.path.basename(file_path):<47} ║\n"
            file_path_display = file_path[:47] if len(file_path) <= 50 else file_path[:44] + "..."
            output += f"║ Path: {file_path_display:<47} ║\n"
            output += f"║ Size: {os.path.getsize(file_path)} bytes{' ' * (47 - len(str(os.path.getsize(file_path))) - 7)} ║\n"
            output += f"╠══════════════════════════════════════════════════════════╣\n"
            
            for key, value in metadata.items():
                value_str = str(value)
                if len(value_str) > 45:
                    value_str = value_str[:42] + "..."
                key_str = key[:20] if len(key) <= 20 else key[:17] + "..."
                output += f"║ {key_str:<20}: {value_str:<27} ║\n"
                
            output += f"╚══════════════════════════════════════════════════════════╝\n\n"
            
            self.metadata_output.insert(tk.END, output)
            self.metadata_output.see(tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to extract metadata: {str(e)}")
            
    def export_metadata_report(self):
        content = self.metadata_output.get(1.0, tk.END)
        if not content.strip():
            messagebox.showwarning("Warning", "No metadata to export.")
            return
            
        filename = filedialog.asksaveasfilename(
            title="Save Metadata Report",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Success", f"Report saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save report: {str(e)}")
                
    def clear_metadata_output(self):
        self.metadata_output.delete(1.0, tk.END)
        
    # Timeline Generator Methods
    def browse_timeline_directory(self):
        dirname = filedialog.askdirectory(title="Select Directory for Timeline Generation")
        if dirname:
            self.timeline_dir_path.set(dirname)
            
    def generate_timeline(self):
        dir_path = self.timeline_dir_path.get()
        if not dir_path or not os.path.exists(dir_path):
            messagebox.showerror("Error", "Please select a valid directory.")
            return
            
        try:
            include_subdirs = self.include_subdirs.get()
            sort_by = self.sort_by.get()
            
            timeline = self.timeline_generator.generate(
                dir_path, 
                include_subdirs=include_subdirs,
                sort_by=sort_by
            )
            
            output = f"╔══════════════════════════════════════════════════════════════════════════╗\n"
            output += f"║ 📅 FILE TIMELINE REPORT                                                  ║\n"
            output += f"╠══════════════════════════════════════════════════════════════════════════╣\n"
            dir_display = dir_path[:70] if len(dir_path) <= 72 else dir_path[:67] + "..."
            output += f"║ Directory: {dir_display:<69} ║\n"
            output += f"║ Include Subdirectories: {str(include_subdirs):<57} ║\n"
            output += f"║ Sort By: {sort_by.capitalize():<69} ║\n"
            output += f"╠══════════════════════════════════════════════════════════════════════════╣\n"
            
            for entry in timeline:
                entry_display = entry[:78] if len(entry) <= 80 else entry[:75] + "..."
                output += f"║ {entry_display:<78} ║\n"
                
            output += f"╚══════════════════════════════════════════════════════════════════════════╝\n\n"
            
            self.timeline_output.insert(tk.END, output)
            self.timeline_output.see(tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate timeline: {str(e)}")
            
    def export_timeline(self):
        content = self.timeline_output.get(1.0, tk.END)
        if not content.strip():
            messagebox.showwarning("Warning", "No timeline to export.")
            return
            
        filename = filedialog.asksaveasfilename(
            title="Save Timeline Report",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Success", f"Timeline saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save timeline: {str(e)}")
                
    def clear_timeline_output(self):
        self.timeline_output.delete(1.0, tk.END)


def main():
    root = tk.Tk()
    app = DigitalForensicsTool(root)
    root.mainloop()


if __name__ == "__main__":
    main()

