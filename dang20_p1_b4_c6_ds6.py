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

def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _pick_distinct_distractors(ans_frac, candidates, fmt_fn):
    ans_val = Fraction(ans_frac)
    ans_str = fmt_fn(ans_val)
    seen_vals = {ans_val}
    chosen = []
    for cand in candidates:
        c_val = Fraction(cand)
        if c_val not in seen_vals:
            seen_vals.add(c_val)
            chosen.append('$%s$' % fmt_fn(c_val))
        if len(chosen) == 3:
            break
    offset = 1
    while len(chosen) < 3:
        c_val = ans_val + Fraction(offset, ans_val.denominator if ans_val.denominator > 1 else 2)
        if c_val not in seen_vals:
            seen_vals.add(c_val)
            chosen.append('$%s$' % fmt_fn(c_val))
        offset += 1
    return ('$%s$' % ans_str), chosen

def bt_dang20_p1_b4_c6_ds6(self):
    # Dạng 20: Hoàn thiện sơ đồ nhân và chia phân số hai bước (TikZ)
    while True:
        f1 = Fraction(random.choice([-5, -3, -2, 2, 3, 5, 7]), random.choice([4, 6, 8, 9]))
        f2 = Fraction(random.choice([-4, -3, 2, 3, 4]), random.choice([5, 7, 10]))
        f3 = Fraction(random.choice([-3, -2, 2, 3, 5]), random.choice([4, 6, 9]))
        if f1.denominator > 1 and f2.denominator > 1 and f3.denominator > 1 and abs(f2) != abs(f3):
            break

    order = random.choice([1, 2])
    if order == 1:
        step1 = f1 * f2
        ans = step1 / f3
        lbl1 = '\\cdot %s' % _fmt_frac(f2)
        lbl2 = ': %s' % _fmt_frac(f3)
        giai_s1 = 'Kết quả ở ô trống giữa là: $%s \\cdot %s = %s$.' % (_fmt_frac(f1), _fmt_frac(f2), _fmt_frac(step1))
        giai_s2 = 'Phân số ở ô dấu hỏi chấm là: $%s : %s = %s \\cdot %s = %s$.' % (_fmt_frac(step1), _fmt_frac(f3), _fmt_frac(step1), _fmt_frac(Fraction(1, 1) / f3), _fmt_frac(ans))
        cands = [step1 * f3, (f1 / f2) / f3, -ans]
    else:
        step1 = f1 / f2
        ans = step1 * f3
        lbl1 = ': %s' % _fmt_frac(f2)
        lbl2 = '\\cdot %s' % _fmt_frac(f3)
        giai_s1 = 'Kết quả ở ô trống giữa là: $%s : %s = %s \\cdot %s = %s$.' % (_fmt_frac(f1), _fmt_frac(f2), _fmt_frac(f1), _fmt_frac(Fraction(1, 1) / f2), _fmt_frac(step1))
        giai_s2 = 'Phân số ở ô dấu hỏi chấm là: $%s \\cdot %s = %s$.' % (_fmt_frac(step1), _fmt_frac(f3), _fmt_frac(ans))
        cands = [step1 / f3, (f1 * f2) * f3, -ans]

    da, ds = _pick_distinct_distractors(ans, cands, _fmt_frac)
    list_1 = ['\\True ' + da] + ds
    random.shuffle(list_1)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (2.2,1.2);\n'
        '\\node at (1.1,0.6) {$%s$};\n'
        '\\draw[line width=1pt, ->] (2.2,0.6) -- (4.4,0.6) node[midway, above=4pt] {$%s$};\n'
        '\\draw[line width=1pt] (4.4,0) rectangle (6.6,1.2);\n'
        '\\node at (5.5,0.6) {\\dots};\n'
        '\\draw[line width=1pt, ->] (6.6,0.6) -- (8.8,0.6) node[midway, above=4pt] {$%s$};\n'
        '\\draw[line width=1pt] (8.8,0) rectangle (11.0,1.2);\n'
        '\\node at (9.9,0.6) {$?$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (_fmt_frac(f1), lbl1, lbl2)

    noidungcauhoi = ('Quan sát sơ đồ tính toán dưới đây, phân số tối giản thích hợp điền vào ô có dấu $?$ là\n%s' % tikz)
    loigiai = ('%s\\\\%s' % (giai_s1, giai_s2))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
