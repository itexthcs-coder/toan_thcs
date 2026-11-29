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


def bt_dang4_p3_b4_c9_hh8(self):
    # Dạng 4: Đường trung trực của cạnh huyền cắt cạnh góc vuông
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = [
            (12, 16, 20),
            (6, 8, 10),
            (18, 24, 30),
            (24, 32, 40),
            (15, 20, 25),
            (30, 40, 50)
        ]
        ab, ac, bc = random.choice(bo_so)
        ic = Rational(bc, 2)
        cm_val = Rational(ic * bc, ac)
        number = Decimal(float(cm_val))
        if cm_val == int(cm_val):
            kq = Decimal(int(cm_val))
        elif abs(float(cm_val)) >= 10:
            kq = number.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        else:
            kq = number.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
        if ',' in kq_str:
            kq_str = kq_str.rstrip('0').rstrip(',')
        ic_str = str(ic).replace('.', ',')
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,0);\n"
            "\\coordinate (B) at (0,3);\n"
            "\\coordinate (C) at (4,0);\n"
            "\\coordinate (I) at ($(B)!0.5!(C)$);\n"
            "\\coordinate (M) at (0.875,0);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (I)--(M);\n"
            "\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n"
            "\\fill (A) circle (1pt) node[below left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (I) circle (1pt) node[above right] {$I$};\n"
            "\\fill (M) circle (1pt) node[below] {$M$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )

        # Nội dung câu hỏi
        noidungcauhoi = ('''Cho tam giác $ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Đường trung trực của cạnh huyền $BC$ cắt cạnh $AC$ tại $M$. Tính độ dài đoạn thẳng $CM$ (đơn vị: $\\text{cm}$, làm tròn kết quả đến chữ số thập phân thứ nhất nếu cần).%s'''
                         % (ab, ac, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Áp dụng định lí Pythagore cho tam giác $ABC$ vuông tại $A$, ta có:\\\\
$BC^2 = AB^2 + AC^2 = %s^2 + %s^2 = %s$, suy ra $BC = %s\\text{ cm}$.\\\\
Gọi $I$ là trung điểm của $BC$, suy ra $IM \\perp BC$ và $IC = \\dfrac{BC}{2} = %s\\text{ cm}$.\\\\
Xét hai tam giác vuông $\\triangle CIM$ (vuông tại $I$) và $\\triangle CAB$ (vuông tại $A$) có góc nhọn $\\widehat{C}$ chung.\\\\
Do đó $\\triangle CIM \\backsim \\triangle CAB$ (một cặp góc nhọn bằng nhau).\\\\
Suy ra $\\dfrac{CM}{CB} = \\dfrac{CI}{CA}$, hay $CM = \\dfrac{CI \\cdot CB}{CA} = \\dfrac{%s \\cdot %s}{%s} \\approx %s\\text{ cm}$.'''
                   % (ab, ac, ab**2 + ac**2, bc, ic_str, ic_str, bc, ac, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
