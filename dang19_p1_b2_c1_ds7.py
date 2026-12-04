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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def fmt_frac(f):
    if f.denominator == 1:
        return str(f.numerator)
    if f.numerator < 0:
        return '-\\frac{%s}{%s}' % (abs(f.numerator), f.denominator)
    return '\\frac{%s}{%s}' % (f.numerator, f.denominator)

def bt_dang19_p1_b2_c1_ds7(self):
    # Dạng 19: Tính khoảng cách giữa hai điểm biểu diễn số hữu tỉ trên trục số (kèm hình TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cases = [
            (Decimal('-1.25'), Fraction(3, 4), -1.25, 0.75),
            (Decimal('-1.5'), Fraction(1, 2), -1.5, 0.5),
            (Decimal('-1.75'), Fraction(1, 4), -1.75, 0.25),
            (Decimal('-2.25'), Fraction(3, 4), -2.25, 0.75)
        ]
        dec_A, frac_B, xA_f, xB_f = random.choice(cases)
        f_A = Fraction(dec_A)
        dist = frac_B - f_A

        s1 = fmt_frac(f_A + frac_B)
        s2 = fmt_frac(-dist)
        s3 = fmt_frac(dist - Fraction(1, 2))
        s4 = fmt_frac(dist + Fraction(1, 2))

        du = ['$%s$' % fmt_frac(dist)]
        da = random.choice(du)
        s = list(set(['$%s$' % x for x in [s1, s2, s3, s4] if '$%s$' % x != da]))
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)

        tikz_pic = (
            '\\begin{center}'
            '\\begin{tikzpicture}[scale=1.2, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
            '\\draw[->, line width=1pt] (-3,0) -- (2,0);'
            '\\foreach \\x in {-2,-1,0,1} { \\draw[line width=1pt] (\\x,0.08) -- (\\x,-0.08) node[below] {$\\x$}; }'
            '\\fill (%s,0) circle (1pt) node[above] {$A$};'
            '\\fill (%s,0) circle (1pt) node[above] {$B$};'
            '\\end{tikzpicture}'
            '\\end{center}'
        ) % (xA_f, xB_f)

        noidungcauhoi = ('Trên trục số như hình vẽ sau, điểm $A$ biểu diễn số hữu tỉ $%s$ và điểm $B$ biểu diễn số hữu tỉ $%s$.%sKhoảng cách giữa hai điểm $A$ và $B$ trên trục số là'
                         % (fmt_num(dec_A), fmt_frac(frac_B), tikz_pic))

        da_d = ('\\True ' + str(da))
        list_1 = [da_d, str(das1), str(das2), str(das3)]
        random.shuffle(list_1)

        loigiai = ('Đổi $%s = %s$. Trên trục số, điểm $B$ nằm bên phải điểm $A$ nên khoảng cách giữa hai điểm $A$ và $B$ là:\\\\'
                   '$%s - \\left(%s\\right) = %s + %s = %s$.'
                   % (fmt_num(dec_A), fmt_frac(f_A), fmt_frac(frac_B), fmt_frac(f_A), fmt_frac(frac_B), fmt_frac(-f_A), fmt_frac(dist)))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
