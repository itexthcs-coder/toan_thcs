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


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_tf_question(noidungcauhoi, pairs):
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        chosen = [random.choice(p) for p in pairs]
        answers = [c[0] for c in chosen]
        if 1 <= count_true_answers(answers) <= 3:
            break

    random.shuffle(chosen)
    shuffled_answers = [c[0] for c in chosen]
    shuffled_solutions = [c[1] for c in chosen]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

def bt_dang19_p2_b3_c4_hh6(self):
    combos = [
        (160, 60, 50),
        (120, 80, 50),
        (80, 30, 25),
        (96, 36, 30),
        (128, 48, 40),
    ]
    a, b, c = random.choice(combos)
    n_o = randint(3, 5)
    cv_hcn = 2 * (a + b)
    thep_2thoi = 8 * c
    thep_1o_cm = cv_hcn + thep_2thoi
    tong_cm = n_o * thep_1o_cm
    tong_m = Fraction(tong_cm, 100)
    tong_m_str = fmt_dec(tong_m)
    s_thoi = ((a // 2) * b) // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (4.8,2.0);\n'
        '\\draw[line width=1pt] (0,1.0)--(1.2,2.0) node[midway, sloped, below] {$%s\\text{ cm}$} --(2.4,1.0)--(1.2,0)--cycle;\n'
        '\\draw[line width=1pt] (3.6,0)--(4.8,1.0)--(3.6,2.0)--(2.4,1.0)--cycle;\n'
        '\\node[above] at (2.4,2.0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,1.0) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (c, a, b)
    )

    noidungcauhoi = (
        'Một người thợ làm khung thép cho ô thoáng khí có dạng hình chữ nhật dài $%s\\text{ cm}$, rộng $%s\\text{ cm}$, '
        'phía trong gắn $2$ hình thoi bằng nhau cạnh $%s\\text{ cm}$ chạm sát các cạnh (như hình vẽ). '
        'Người đó cần làm tất cả $%s$ ô thoáng như vậy (coi các mối hàn không đáng kể). Xét tính đúng sai của các khẳng định sau:\n%s' % (a, b, c, n_o, tikz)
    )

    p1 = [
        ('\\True Độ dài thép làm khung hình chữ nhật ngoài của một ô thoáng là $%s\\text{ cm}$' % cv_hcn,
         'Đúng. Chu vi khung chữ nhật là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (a, b, cv_hcn)),
        ('Độ dài thép làm khung hình chữ nhật ngoài của một ô thoáng là $%s\\text{ cm}$' % (a + b),
         'Sai. Chu vi khung chữ nhật là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (a, b, cv_hcn)),
    ]
    p2 = [
        ('\\True Độ dài thép làm $2$ hình thoi bên trong của một ô thoáng là $%s\\text{ cm}$' % thep_2thoi,
         'Đúng. Mỗi hình thoi có chu vi $4 \\cdot %s = %s\\text{ (cm)}$, nên $2$ hình thoi cần $2 \\cdot %s = %s\\text{ (cm)}$.' % (c, 4 * c, 4 * c, thep_2thoi)),
        ('Độ dài thép làm $2$ hình thoi bên trong của một ô thoáng là $%s\\text{ cm}$' % (4 * c),
         'Sai. $%s\\text{ cm}$ là chu vi của $1$ hình thoi; $2$ hình thoi cần $2 \\cdot %s = %s\\text{ (cm)}$.' % (4 * c, 4 * c, thep_2thoi)),
    ]
    p3 = [
        ('\\True Để làm $%s$ ô thoáng như trên cần tổng cộng $%s\\text{ m}$ thép' % (n_o, tong_m_str),
         'Đúng. Một ô thoáng cần $%s + %s = %s\\text{ (cm)}$, suy ra $%s$ ô thoáng cần $%s \\cdot %s = %s\\text{ (cm)} = %s\\text{ (m)}$.' % (cv_hcn, thep_2thoi, thep_1o_cm, n_o, n_o, thep_1o_cm, tong_cm, tong_m_str)),
        ('Để làm $%s$ ô thoáng như trên cần tổng cộng $%s\\text{ m}$ thép' % (n_o, fmt_dec(Fraction(thep_1o_cm, 100))),
         'Sai. $%s\\text{ m}$ chỉ đủ làm $1$ ô thoáng; làm $%s$ ô thoáng cần $%s\\text{ m}$ thép.' % (fmt_dec(Fraction(thep_1o_cm, 100)), n_o, tong_m_str)),
    ]
    p4 = [
        ('\\True Diện tích của một hình thoi bên trong ô thoáng bằng $%s\\text{ cm}^2$' % s_thoi,
         'Đúng. Mỗi hình thoi có hai đường chéo dài $%s : 2 = %s\\text{ (cm)}$ và $%s\\text{ cm}$, nên diện tích là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a, a // 2, b, a // 2, b, s_thoi)),
        ('Diện tích của một hình thoi bên trong ô thoáng bằng $%s\\text{ cm}^2$' % (c * c),
         'Sai. Hình thoi có hai đường chéo là $%s\\text{ cm}$ và $%s\\text{ cm}$ nên diện tích là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a // 2, b, a // 2, b, s_thoi)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
