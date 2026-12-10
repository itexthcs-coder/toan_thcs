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
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        if abs(val) < 1e-12:
            return '0'
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    return str(val)

def fmt_poly(terms):
    if isinstance(terms, dict):
        items = sorted(terms.items(), key=lambda kv: -kv[0])
        seq = [(c, d) for d, c in items]
    else:
        seq = list(terms)
    res = []
    for coef, deg in seq:
        if coef == 0:
            continue
        if isinstance(coef, Fraction):
            num, den = coef.numerator, coef.denominator
            is_neg = num < 0
            abs_num = abs(num)
            if den == 1:
                c_str = str(abs_num)
            else:
                c_str = '\\dfrac{%s}{%s}' % (abs_num, den)
            is_one = (abs_num == 1 and den == 1)
        elif isinstance(coef, Decimal):
            is_neg = coef < 0
            abs_c = abs(coef)
            c_str = fmt_num(abs_c)
            is_one = (abs_c == 1)
        elif isinstance(coef, float):
            is_neg = coef < 0
            abs_c = abs(coef)
            c_str = fmt_num(abs_c)
            is_one = (abs(abs_c - 1.0) < 1e-9)
        else:
            is_neg = coef < 0
            abs_c = abs(coef)
            c_str = str(abs_c)
            is_one = (abs_c == 1)
        if deg == 0:
            term_body = c_str
        elif deg == 1:
            term_body = 'x' if is_one else '%sx' % c_str
        else:
            term_body = 'x^%s' % deg if is_one else '%sx^%s' % (c_str, deg)
        if not res:
            res.append(('-%s' % term_body) if is_neg else term_body)
        else:
            res.append(('- %s' % term_body) if is_neg else ('+ %s' % term_body))
    return ' '.join(res) if res else '0'

def fmt_factor(s):
    if s.startswith('-'):
        return '(%s)' % s
    return s

def mul_poly_dicts(p, q):
    res = {}
    for dp, cp in p.items():
        for dq, cq in q.items():
            d = dp + dq
            res[d] = res.get(d, 0) + cp * cq
    return {d: c for d, c in res.items() if c != 0}

def pick_distinct_wrongs(true_str, cand_list):
    seen = {true_str}
    wrongs = []
    for c in cand_list:
        if c not in seen:
            seen.add(c)
            wrongs.append(c)
        if len(wrongs) == 3:
            break
    return wrongs

def bt_dang2_p1_b4_c7_ds7(self):
    # Dạng 2: Nhận biết các tính chất của phép nhân đa thức một biến
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    v1, v2, v3 = random.choice([('A', 'B', 'C'), ('P', 'Q', 'R'), ('M', 'N', 'K'), ('F', 'G', 'H')])
    if dang == '1':
        true_pool = [
            '$%s \\cdot %s = %s \\cdot %s$' % (v1, v2, v2, v1),
            '$(%s \\cdot %s) \\cdot %s = %s \\cdot (%s \\cdot %s)$' % (v1, v2, v3, v1, v2, v3),
            '$%s \\cdot (%s + %s) = %s \\cdot %s + %s \\cdot %s$' % (v1, v2, v3, v1, v2, v1, v3),
        ]
        false_pool = [
            '$%s \\cdot (%s + %s) = %s \\cdot %s + %s$' % (v1, v2, v3, v1, v2, v3),
            '$(%s \\cdot %s) \\cdot %s = %s \\cdot %s + %s \\cdot %s$' % (v1, v2, v3, v1, v3, v2, v3),
            '$%s \\cdot (%s + %s) = (%s + %s) \\cdot (%s + %s)$' % (v1, v2, v3, v1, v2, v1, v3),
            '$%s \\cdot (%s \\cdot %s) = (%s \\cdot %s) \\cdot (%s \\cdot %s)$' % (v1, v2, v3, v1, v2, v1, v3),
        ]
        da = random.choice(true_pool)
        wrongs = pick_distinct_wrongs(da, false_pool)
        noidungcauhoi = ('Cho $%s, %s, %s$ là các đa thức một biến. Khẳng định nào sau đây \\textbf{đúng}?' % (v1, v2, v3))
        loigiai = ('Phép nhân đa thức một biến có các tính chất giao hoán ($%s \\cdot %s = %s \\cdot %s$), kết hợp ($(%s \\cdot %s) \\cdot %s = %s \\cdot (%s \\cdot %s)$) và phân phối đối với phép cộng ($%s \\cdot (%s + %s) = %s \\cdot %s + %s \\cdot %s$).\\\\\nDo đó khẳng định đúng là %s.'
                   % (v1, v2, v2, v1, v1, v2, v3, v1, v2, v3, v1, v2, v3, v1, v2, v1, v3, da))
    else:
        true_pool = [
            '$%s \\cdot %s = %s \\cdot %s$' % (v1, v2, v2, v1),
            '$(%s \\cdot %s) \\cdot %s = %s \\cdot (%s \\cdot %s)$' % (v1, v2, v3, v1, v2, v3),
            '$%s \\cdot (%s + %s) = %s \\cdot %s + %s \\cdot %s$' % (v1, v2, v3, v1, v2, v1, v3),
            '$(%s + %s) \\cdot %s = %s \\cdot %s + %s \\cdot %s$' % (v2, v3, v1, v2, v1, v3, v1),
        ]
        false_pool = [
            '$%s \\cdot (%s + %s) = %s \\cdot %s + %s$' % (v1, v2, v3, v1, v2, v3),
            '$(%s \\cdot %s) \\cdot %s = %s \\cdot %s + %s \\cdot %s$' % (v1, v2, v3, v1, v3, v2, v3),
            '$%s \\cdot (%s \\cdot %s) = (%s \\cdot %s) \\cdot (%s \\cdot %s)$' % (v1, v2, v3, v1, v2, v1, v3),
        ]
        da = random.choice(false_pool)
        wrongs = pick_distinct_wrongs(da, true_pool)
        noidungcauhoi = ('Cho $%s, %s, %s$ là các đa thức một biến. Khẳng định nào sau đây \\textbf{sai}?' % (v1, v2, v3))
        loigiai = ('Phép nhân đa thức có tính chất giao hoán, kết hợp và phân phối đối với phép cộng nên các đẳng thức đúng gồm giao hoán, kết hợp và nhân phân phối vào từng hạng tử trong ngoặc.\\\\\nKhẳng định sai là %s.' % da)
    da_d = '\\True ' + da
    list_1 = [da_d] + wrongs
    random.shuffle(list_1)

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
