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


def bt_dang16_p3_b4_c9_hh8(self):
    # Dạng 16: Ứng dụng thực tiễn - So sánh và tính chiều cao cầu trượt có cùng độ dốc
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = [
            ('3,5', '1,4', 10, 4),
            ('4,5', '1,8', 15, 6),
            ('2,5', '1,2', 10, '4,8'),
            ('3,2', '1,6', 11, '5,5'),
            ('4,2', '1,4', 12, 4),
            ('5,5', '2,2', 15, 6)
        ]
        l1_s, h1_s, l2, h2 = random.choice(bo_so)
        kq_str = str(h2)
        bang_args = (l1_s, l2, h1_s)
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (H) at (0,0);\n"
            "\\coordinate (B) at (0,1.5);\n"
            "\\coordinate (A) at (2.2,0);\n"
            "\\coordinate (H1) at (3.5,0);\n"
            "\\coordinate (B1) at (3.5,2.7);\n"
            "\\coordinate (A1) at (7.5,0);\n"
            "\\draw[line width=1pt] (A)--(B)--(H)--cycle (A1)--(B1)--(H1)--cycle;\n"
            "\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n"
            "\\draw[line width=1pt] (3.5,0.25)--(3.75,0.25)--(3.75,0);\n"
            "\\fill (A) circle (1pt) node[below] {$A$};\n"
            "\\fill (B) circle (1pt) node[above] {$B$};\n"
            "\\fill (H) circle (1pt) node[below left] {$H$};\n"
            "\\fill (A1) circle (1pt) node[below] {$A'$};\n"
            "\\fill (B1) circle (1pt) node[above] {$B'$};\n"
            "\\fill (H1) circle (1pt) node[below left] {$H'$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )
        bang_so = (
            "\\begin{center}\n"
            "\\begin{tabular}{|l|c|c|}\n"
            "\\hline\n"
            "\\textbf{Thông số kĩ thuật} & \\textbf{Cầu trượt trẻ em} & \\textbf{Cầu trượt người lớn} \\\\\n"
            "\\hline\n"
            "Chiều dài mặt trượt & $%s\\text{ m}$ & $%s\\text{ m}$ \\\\\n"
            "\\hline\n"
            "Độ cao đỉnh cầu trượt & $%s\\text{ m}$ & $?\\text{ m}$ \\\\\n"
            "\\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
        ) % bang_args

        # Nội dung câu hỏi
        noidungcauhoi = ('''Một công viên giải trí lắp đặt hai cầu trượt thẳng có cùng độ nghiêng so với mặt đất như bảng số liệu và mô hình hai tam giác vuông $\\triangle AHB$ (vuông tại $H$) và $\\triangle A'H'B'$ (vuông tại $H'$) dưới đây. Hỏi độ cao đỉnh cầu trượt người lớn là bao nhiêu mét?%s%s'''
                         % (bang_so, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Vì hai cầu trượt có cùng độ nghiêng so với mặt đất nên $\\widehat{HAB} = \\widehat{H'A'B'}$.\\\\
Xét hai tam giác vuông $\\triangle A'H'B'$ (vuông tại $H'$) và $\\triangle AHB$ (vuông tại $H$) có $\\widehat{H'A'B'} = \\widehat{HAB}$.\\\\
Do đó $\\triangle A'H'B' \\backsim \\triangle AHB$ (một cặp góc nhọn bằng nhau).\\\\
Suy ra $\\dfrac{B'H'}{BH} = \\dfrac{A'B'}{AB}$.\\\\
Thay số vào tỉ lệ thức, ta được độ cao đỉnh cầu trượt người lớn là:\\\\
$B'H' = \\dfrac{BH \\cdot A'B'}{AB} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ m}$.'''
                   % (h1_s, l2, l1_s, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
