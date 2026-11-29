import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang20_p3_b4_c9_hh8(self):
    # Dạng 20: Ứng dụng thực tiễn - Tính vị trí chướng ngại vật trong chùm sáng đèn pha ô tô
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = [
            ('0,8', 32, '0,5', 20, 12),
            ('0,8', 40, '0,6', 30, 10),
            ('0,9', 36, '0,6', 24, 12),
            ('1,0', 35, '0,6', 21, 14),
            ('0,8', 24, '0,5', 15, 9),
            ('0,9', 45, '0,5', 25, 20)
        ]
        cao_den, tam_xa, cao_vat, kc_vat_den, kq_d = random.choice(bo_so)
        kq_str = str(kq_d)
        bang_args = (cao_den, tam_xa, cao_vat)
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,0);\n"
            "\\coordinate (B) at (0,2.2);\n"
            "\\coordinate (C) at (5.5,0);\n"
            "\\coordinate (D) at (2.2,0);\n"
            "\\coordinate (E) at (2.2,1.32);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E);\n"
            "\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n"
            "\\draw[line width=1pt] (2.2,0.22)--(2.42,0.22)--(2.42,0);\n"
            "\\fill (A) circle (1pt) node[below left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (D) circle (1pt) node[below] {$D$};\n"
            "\\fill (E) circle (1pt) node[above right] {$E$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )
        bang_so = (
            "\\begin{center}\n"
            "\\begin{tabular}{|l|c|}\n"
            "\\hline\n"
            "\\textbf{Đại lượng} & \\textbf{Giá trị đo} \\\\\n"
            "\\hline\n"
            "Độ cao đèn pha ($AB$) & $%s\\text{ m}$ \\\\\n"
            "\\hline\n"
            "Tầm chiếu sáng trên mặt đường ($AC$) & $%s\\text{ m}$ \\\\\n"
            "\\hline\n"
            "Chiều cao chướng ngại vật ($DE$) & $%s\\text{ m}$ \\\\\n"
            "\\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
        ) % bang_args

        # Nội dung câu hỏi
        noidungcauhoi = ('''Đèn pha của một chiếc ô tô đặt ở vị trí $B$ có độ cao $AB = %s\\text{ m}$ so với mặt đường nằm ngang. Khi bật đèn chiếu gần, mép trên của chùm sáng đi thẳng và chạm mặt đường ở vị trí $C$ cách đầu xe $AC = %s\\text{ m}$. Một chướng ngại vật $DE$ cao $%s\\text{ m}$ đặt thẳng đứng trên mặt đường chắn ngang chùm sáng tại điểm $E$ (như bảng thông số và hình minh họa). Hỏi chướng ngại vật đang cách đầu xe một khoảng $AD$ bằng bao nhiêu mét?%s%s'''
                         % (cao_den, tam_xa, cao_vat, bang_so, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Xét hai tam giác vuông $\\triangle CDE$ (vuông tại $D$) và $\\triangle CAB$ (vuông tại $A$) có góc nhọn $\\widehat{C}$ chung.\\\\
Do đó $\\triangle CDE \\backsim \\triangle CAB$ (một cặp góc nhọn bằng nhau).\\\\
Suy ra $\\dfrac{CD}{CA} = \\dfrac{DE}{AB}$.\\\\
Thay số đã biết vào tỉ lệ thức trên, ta được:\\\\
$CD = \\dfrac{CA \\cdot DE}{AB} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ m}$.\\\\
Vậy chướng ngại vật đang cách đầu xe một khoảng là:\\\\
$AD = AC - CD = %s - %s = %s\\text{ m}$.'''
                   % (tam_xa, cao_vat, cao_den, kc_vat_den, tam_xa, kc_vat_den, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
