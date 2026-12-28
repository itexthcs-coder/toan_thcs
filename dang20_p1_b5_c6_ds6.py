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

def bt_dang20_p1_b5_c6_ds6(self):
    # Dạng 20: Tìm giá trị chưa biết trên mô hình đoạn thẳng chia phần của hai bài toán phân số (TikZ)
    n = random.choice([4, 5])
    m = random.choice([2, 3])
    k = random.choice([8, 10, 12, 15, 20])
    total = n * k
    part = m * k
    mode = random.choice(['find_part', 'find_total'])

    ticks = '\n'.join('\\draw[line width=1pt] (%s,-0.12) -- (%s,0.12);' % (round(i * 6.0 / n, 2), round(i * 6.0 / n, 2)) for i in range(n + 1))
    mid_part = round((m * 6.0 / n) / 2.0, 2)
    end_part = round(m * 6.0 / n, 2)

    if mode == 'find_part':
        top_lbl = str(total)
        bot_lbl = '?'
        ans = Fraction(part, 1)
        cands = [Fraction(total * n, m), Fraction(k, 1), Fraction(total - part, 1)]
        giai = 'Cả đoạn thẳng có giá trị $%s$ được chia làm $%s$ phần bằng nhau; đoạn dấu $?$ gồm $%s$ phần nên có giá trị bằng $\\dfrac{%s}{%s}$ của $%s$:\\\\$%s \\cdot \\dfrac{%s}{%s} = %s$.' % (total, n, m, m, n, total, total, m, n, part)
    else:
        top_lbl = '?'
        bot_lbl = str(part)
        ans = Fraction(total, 1)
        cands = [Fraction(part * m, n), Fraction(k, 1), Fraction(part * (n + 1), 1)]
        giai = 'Đoạn có giá trị $%s$ gồm $%s$ phần trong tổng số $%s$ phần bằng nhau, nên $%s$ bằng $\\dfrac{%s}{%s}$ của cả đoạn thẳng:\\\\$%s : \\dfrac{%s}{%s} = %s$.' % (part, m, n, part, m, n, part, m, n, total)

    da, ds = _pick_distinct_distractors(ans, cands, _fmt_frac)
    list_1 = ['\\True ' + da] + ds
    random.shuffle(list_1)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (6,0);\n'
        '%s\n'
        '\\draw[line width=0.8pt, dashed] (0,0) .. controls (1.5,0.9) and (4.5,0.9) .. (6,0);\n'
        '\\node[above] at (3,0.75) {$%s$};\n'
        '\\draw[line width=0.8pt, dashed] (0,0) .. controls (%s,-0.75) and (%s,-0.75) .. (%s,0);\n'
        '\\node[below] at (%s,-0.6) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (ticks, top_lbl, round(end_part * 0.25, 2), round(end_part * 0.75, 2), end_part, mid_part, bot_lbl)

    noidungcauhoi = ('Quan sát mô hình đoạn thẳng được chia thành $%s$ phần bằng nhau dưới đây, số thích hợp điền vào dấu $?$ là\n%s' % (n, tikz))
    loigiai = giai

    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
