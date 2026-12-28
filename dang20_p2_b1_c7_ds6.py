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


def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang20_p2_b1_c7_ds6(self):
    # Dạng 20 (Thực tế): Thước đo mực nước sông qua 4 ngày (TikZ thước đo cố định tọa độ)
    # Fixed TikZ ruler with 0m baseline and marks A, B, C, D
    # Let step_m = 0.25 or 0.20 m per tick? Wait: put explicit measured numbers from table & ruler!
    # Day 1: -0,45 m; Day 2: -0,8 m; Day 3: 0 m; Day 4: +0,35 m
    v1 = -random.choice([35, 45, 55])   # /100 -> -0,35 .. -0,55
    v2 = -random.choice([7, 8, 9]) * 10 # /100 -> -0,7 .. -0,9
    v3 = 0
    v4 = random.choice([25, 35, 45])    # /100 -> +0,25 .. +0,45

    s1 = _fmt_dec_int_p10(v1, 2)
    s2 = _fmt_dec_int_p10(v2, 2)
    s4 = _fmt_dec_int_p10(v4, 2)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,3.6);\n'
        '\\draw[line width=1pt, dashed] (0,1.8) -- (4.2,1.8);\n'
        '\\draw[line width=1pt] (-0.15,1.8) -- (0.15,1.8);\n'
        '\\node[left=4pt] at (-0.15,1.8) {$0\\text{ m}$};\n'
        '\\fill (1.6,2.7) circle (1.5pt) node[right=4pt] {Ngày 4: $+%s\\text{ m}$};\n'
        '\\fill (1.6,1.8) circle (1.5pt) node[above right=2pt] {Ngày 3: $0\\text{ m}$};\n'
        '\\fill (1.6,1.1) circle (1.5pt) node[right=4pt] {Ngày 1: $%s\\text{ m}$};\n'
        '\\fill (1.6,0.4) circle (1.5pt) node[right=4pt] {Ngày 2: $%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (s4, s1, s2)

    noidungcauhoi = ('Quan sát thước đo mực nước sông so với mức chuẩn $0\\text{ m}$ trong 4 ngày liên tiếp dưới đây (dưới mức chuẩn ghi bằng số thập phân âm). Xét tính đúng, sai của các khẳng định sau:\n%s' % tikz)

    l1 = [
        ('\\True Ngày thứ hai có mực nước sông thấp nhất ($%s\\text{ m}$)' % s2,
         'Đúng. Vì $%s < %s < 0 < %s$ nên ngày thứ hai mực nước thấp nhất.' % (s2, s1, s4)),
        ('Ngày thứ nhất có mực nước sông thấp nhất ($%s\\text{ m}$)' % s1,
         'Sai. Vì $%s < %s$ nên mực nước ngày thứ hai thấp hơn ngày thứ nhất.' % (s2, s1))
    ]
    l2 = [
        ('\\True Mực nước ngày thứ nhất viết dưới dạng phân số thập phân là $\\dfrac{%s}{100}\\text{ m}$' % v1,
         'Đúng. Số $%s$ có $2$ chữ số phần thập phân nên $%s = \\dfrac{%s}{100}$.' % (s1, s1, v1)),
        ('Mực nước ngày thứ hai viết dưới dạng phân số thập phân có mẫu nhỏ nhất là $\\dfrac{%s}{100}\\text{ m}$' % v2,
         'Sai. $%s = \\dfrac{%s}{10}$, nên mẫu thập phân nhỏ nhất là $10$.' % (s2, v2 // 10))
    ]
    l3 = [
        ('\\True Số đối của số đo mực nước ngày thứ nhất là $%s$' % s1[1:],
         'Đúng. Số đối của $%s$ là $%s$.' % (s1, s1[1:])),
        ('Mực nước ngày thứ hai cao hơn mực nước ngày thứ nhất',
         'Sai. Vì $%s > %s$ nên $%s < %s$, tức mực nước ngày thứ hai thấp hơn ngày thứ nhất.' % (s2[1:], s1[1:], s2, s1))
    ]
    l4 = [
        ('\\True Sắp xếp các số đo mực nước theo thứ tự giảm dần là: $%s;\\;0;\\;%s;\\;%s$' % (s4, s1, s2),
         'Đúng. Vì $%s > 0 > %s > %s$.' % (s4, s1, s2)),
        ('Có đúng $3$ ngày mực nước nằm dưới mức chuẩn $0\\text{ m}$',
         'Sai. Ngày thứ 3 mực nước đúng bằng $0\\text{ m}$, nên chỉ có $2$ ngày nằm dưới mức chuẩn.')
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
