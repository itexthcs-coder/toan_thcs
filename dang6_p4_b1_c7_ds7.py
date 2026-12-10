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

def bt_dang6_p4_b1_c7_ds7(self):
    # Dạng 6: Lập biểu thức biểu thị diện tích phần hình học phức hợp (Cắt ghép hình)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a_val = random.choice([12, 14, 15, 16, 18, 20])
        b_val = random.choice([2, 2.5, 3, 3.5, 4])
        while a_val <= 2 * b_val:
            b_val = random.choice([2, 2.5, 3])
            
        s_big = a_val * a_val
        s_small = 4 * (b_val * b_val)
        s_rem = s_big - s_small
        
        str_a = fmt_num(a_val)
        str_b = fmt_num(b_val)
        str_s_big = fmt_num(s_big)
        str_s_small = fmt_num(s_small)
        str_s_rem = fmt_num(s_rem)
        
        tikz = ('\\begin{center}\n'
                '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
                '\\coordinate (A) at (0,0);\n'
                '\\coordinate (B) at (4,0);\n'
                '\\coordinate (C) at (4,4);\n'
                '\\coordinate (D) at (0,4);\n'
                '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
                '\\draw[line width=1pt, dashed] (0.9,0)--(0.9,0.9)--(0,0.9);\n'
                '\\draw[line width=1pt, dashed] (3.1,0)--(3.1,0.9)--(4,0.9);\n'
                '\\draw[line width=1pt, dashed] (3.1,4)--(3.1,3.1)--(4,3.1);\n'
                '\\draw[line width=1pt, dashed] (0.9,4)--(0.9,3.1)--(0,3.1);\n'
                '\\fill (A) circle (1pt) (B) circle (1pt) (C) circle (1pt) (D) circle (1pt);\n'
                '\\node[below] at (2,0) {$a$};\n'
                '\\node[left] at (0,2) {$a$};\n'
                '\\node[above] at (0.45,0.9) {$b$};\n'
                '\\node[right] at (0.9,0.45) {$b$};\n'
                '\\end{tikzpicture}\n'
                '\\end{center}')
                
        noidungcauhoi = ('Một miếng bìa hình vuông có cạnh là $a\\text{ (cm)}$. Người ta cắt đi ở bốn góc bốn hình vuông nhỏ bằng nhau, mỗi hình vuông nhỏ có cạnh là $b\\text{ (cm)}$ (với $a > 2b$) như hình vẽ minh họa dưới đây.%s'
                         'a) Viết biểu thức đại số biểu thị diện tích phần bìa còn lại.\\\\ '
                         'b) Tính diện tích phần bìa còn lại khi $a = %s\\text{ cm}$ và $b = %s\\text{ cm}$.'
                         % (tikz, str_a, str_b))
                         
        loigiai = ('\\begin{enumEX}[a)]{1}\n'
                   '\\item Diện tích của miếng bìa hình vuông ban đầu là: $a \\cdot a = a^2\\text{ (cm}^2\\text{)}$.\\\\ '
                   'Diện tích của mỗi hình vuông nhỏ bị cắt đi ở góc là: $b \\cdot b = b^2\\text{ (cm}^2\\text{)}$.\\\\ '
                   'Tổng diện tích của bốn hình vuông nhỏ bị cắt đi là: $4b^2\\text{ (cm}^2\\text{)}$.\\\\ '
                   'Vậy biểu thức đại số biểu thị diện tích phần bìa còn lại là: $S = a^2 - 4b^2\\text{ (cm}^2\\text{)}$.\n'
                   '\\item Thay $a = %s$ và $b = %s$ vào biểu thức $S = a^2 - 4b^2$, ta được:\\\\ '
                   '$S = (%s)^2 - 4 \\cdot (%s)^2 = %s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\ '
                   'Vậy diện tích phần bìa còn lại là $%s\\text{ cm}^2$.\n'
                   '\\end{enumEX}'
                   % (str_a, str_b, str_a, str_b, str_s_big, str_s_small, str_s_rem, str_s_rem))
                   
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
