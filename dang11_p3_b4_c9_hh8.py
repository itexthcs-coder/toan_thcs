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


def bt_dang11_p3_b4_c9_hh8(self):
    # Dạng 11: Tính khoảng cách từ giao điểm hai đường chéo hình thoi đến cạnh
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = [
            (5, 8, 4, 3),
            (5, 6, 3, 4),
            (10, 16, 8, 6),
            (10, 12, 6, 8),
            (13, 24, 12, 5),
            (13, 10, 5, 12)
        ]
        ab, ac, oa, ob = random.choice(bo_so)
        oh_val = Rational(oa * ob, ab)
        number = Decimal(float(oh_val))
        kq = number.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP) if oh_val != int(oh_val) else Decimal(int(oh_val))
        kq_str = str(kq).replace('.', ',')
        if ',' in kq_str:
            kq_str = kq_str.rstrip('0').rstrip(',')
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (A) at (-2.5,0);\n"
            "\\coordinate (C) at (2.5,0);\n"
            "\\coordinate (B) at (0,1.6);\n"
            "\\coordinate (D) at (0,-1.6);\n"
            "\\coordinate (H) at ($(A)!(O)!(B)$);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D) (O)--(H);\n"
            "\\fill (A) circle (1pt) node[left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above] {$B$};\n"
            "\\fill (C) circle (1pt) node[right] {$C$};\n"
            "\\fill (D) circle (1pt) node[below] {$D$};\n"
            "\\fill (O) circle (1pt) node[below right] {$O$};\n"
            "\\fill (H) circle (1pt) node[above left] {$H$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )

        # Nội dung câu hỏi
        noidungcauhoi = ('''Cho hình thoi $ABCD$ có cạnh bằng $%s\\text{ cm}$, đường chéo $AC = %s\\text{ cm}$. Từ giao điểm $O$ của hai đường chéo, kẻ $OH \\perp AB$ tại $H$. Tính độ dài đoạn thẳng $OH$ (đơn vị: $\\text{cm}$, làm tròn đến chữ số thập phân thứ hai nếu cần).%s'''
                         % (ab, ac, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Vì $ABCD$ là hình thoi nên hai đường chéo $AC$ và $BD$ vuông góc với nhau tại trung điểm $O$ của mỗi đường.\\\\
Suy ra $OA = \\dfrac{AC}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$ và tam giác $AOB$ vuông tại $O$.\\\\
Áp dụng định lí Pythagore cho tam giác $AOB$ vuông tại $O$, ta có:\\\\
$OB^2 = AB^2 - OA^2 = %s^2 - %s^2 = %s$, suy ra $OB = %s\\text{ cm}$.\\\\
Xét hai tam giác vuông $\\triangle OHA$ (vuông tại $H$) và $\\triangle BOA$ (vuông tại $O$) có góc nhọn $\\widehat{OAB}$ chung.\\\\
Do đó $\\triangle OHA \\backsim \\triangle BOA$ (một cặp góc nhọn bằng nhau).\\\\
Suy ra $\\dfrac{OH}{OB} = \\dfrac{OA}{AB}$, hay $OH = \\dfrac{OA \\cdot OB}{AB} = \\dfrac{%s \\cdot %s}{%s} \\approx %s\\text{ cm}$.'''
                   % (ac, oa, ab, oa, ab**2 - oa**2, ob, oa, ob, ab, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
