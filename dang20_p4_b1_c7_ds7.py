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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        return str(round(val, 6)).replace('.', ',')
    if isinstance(val, Decimal):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def bt_dang20_p4_b1_c7_ds7(self):
    # Dạng 20: Ứng dụng thực tế - Tính chi phí lát gạch nền nhà
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        gia_gach = random.choice([150, 160, 180, 200, 220])
        tien_cong = random.choice([60, 70, 80, 90])
        tong_m2 = gia_gach + tien_cong
        van_chuyen = random.choice([250, 300, 350, 400])
        
        a_val = random.choice([6.5, 7.5, 8.5, 9.5, 10.5])
        b_val = random.choice([4, 5, 6])
        
        dien_tich = a_val * b_val
        tong_cp = tong_m2 * dien_tich + van_chuyen
        
        str_a = fmt_num(a_val)
        str_b = fmt_num(b_val)
        str_dt = fmt_num(dien_tich)
        str_cp = fmt_num(tong_cp)
        
        tikz = ('\\begin{center}\n'
                '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
                '\\coordinate (A) at (0,0);\n'
                '\\coordinate (B) at (5,0);\n'
                '\\coordinate (C) at (5,2.5);\n'
                '\\coordinate (D) at (0,2.5);\n'
                '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
                '\\fill (A) circle (1pt) (B) circle (1pt) (C) circle (1pt) (D) circle (1pt);\n'
                '\\node[below] at (2.5,0) {$a\\text{ (m)}$};\n'
                '\\node[left] at (0,1.25) {$b\\text{ (m)}$};\n'
                '\\end{tikzpicture}\n'
                '\\end{center}')
                
        noidungcauhoi = ('Bác Minh muốn lát gạch cho một khoảng sân hình chữ nhật có chiều dài $a\\text{ (m)}$ và chiều rộng $b\\text{ (m)}$ (như hình vẽ). Giá mỗi mét vuông gạch lát là $%s$ nghìn đồng và tiền công thợ lát là $%s$ nghìn đồng mỗi mét vuông. Ngoài ra, bác Minh phải trả thêm $%s$ nghìn đồng tiền vận chuyển vật liệu.%s'
                         'a) Viết biểu thức đại số biểu thị tổng chi phí (đơn vị: nghìn đồng) để bác Minh hoàn thiện việc lát sân.\\\\ '
                         'b) Tính tổng chi phí khi sân có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$.'
                         % (gia_gach, tien_cong, van_chuyen, tikz, str_a, str_b))
                         
        loigiai = ('\\begin{enumEX}[a)]{1}\n'
                   '\\item Diện tích khoảng sân hình chữ nhật là: $ab\\text{ (m}^2\\text{)}$.\\\\ '
                   'Tổng chi phí tiền gạch và tiền công thợ cho mỗi mét vuông sân là: $%s + %s = %s$ (nghìn đồng).\\\\ '
                   'Cộng thêm $%s$ nghìn đồng tiền vận chuyển, biểu thức đại số biểu thị tổng chi phí lát sân là:\\\\ '
                   '$C = %sab + %s$ (nghìn đồng).\n'
                   '\\item Thay $a = %s$ và $b = %s$ vào biểu thức $C = %sab + %s$, ta được:\\\\ '
                   '$C = %s \\cdot %s \\cdot %s + %s = %s \\cdot %s + %s = %s + %s = %s$ (nghìn đồng).\\\\ '
                   'Vậy tổng chi phí để bác Minh hoàn thiện việc lát sân là $%s$ nghìn đồng.\n'
                   '\\end{enumEX}'
                   % (gia_gach, tien_cong, tong_m2, van_chuyen, tong_m2, van_chuyen,
                      str_a, str_b, tong_m2, van_chuyen,
                      tong_m2, str_a, str_b, van_chuyen, tong_m2, str_dt, van_chuyen, fmt_num(tong_m2 * dien_tich), van_chuyen, str_cp, str_cp))
                      
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
