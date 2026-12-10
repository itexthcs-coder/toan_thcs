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

def add_poly_dicts(p, q, sign=1):
    res = {}
    for d in set(p) | set(q):
        v = p.get(d, 0) + sign * q.get(d, 0)
        if v != 0:
            res[d] = v
    return res

def eval_poly(p, x0):
    return sum(c * (x0 ** d) for d, c in p.items())

def bt_dang18_p2_b4_c7_ds7(self):
    # Dạng 18: Lập đa thức biểu thị diện tích mảnh vườn hình chữ nhật từ số cọc rào
    # Giống bài 7.29: khoảng cách 0,1m hoặc 0,2m, chênh lệch cọc k = 20 (hoặc 10, 15)
    d_step = random.choice([Decimal('0.1'), Decimal('0.2')])
    k_diff = random.choice([10, 15, 20])
    x0 = random.choice([21, 31, 41])

    # Số cọc chiều rộng là x (x >= 2) -> số khoảng là x - 1 -> rộng = d*(x - 1)
    # Số cọc chiều dài là x + k -> số khoảng là x + k - 1 -> dài = d*(x + k - 1)
    d2 = d_step * d_step
    # S(x) = d2 * (x - 1)*(x + k - 1) = d2 * (x^2 + (k - 2)x - (k - 1))
    s_inner = mul_poly_dicts({1: 1, 0: -1}, {1: 1, 0: k_diff - 1})
    s_dict = mul_poly_dicts({0: d2}, s_inner)
    w_x0 = d_step * Decimal(x0 - 1)
    l_x0 = d_step * Decimal(x0 + k_diff - 1)
    area_x0 = w_x0 * l_x0

    tikz_str = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6,3);\n'
        '\\foreach \\px in {0,0.6,1.2,1.8,2.4,3.0,3.6,4.2,4.8,5.4,6.0} {\n'
        '  \\fill (\\px,0) circle (1.5pt);\n'
        '  \\fill (\\px,3) circle (1.5pt);\n'
        '}\n'
        '\\foreach \\py in {0.6,1.2,1.8,2.4} {\n'
        '  \\fill (0,\\py) circle (1.5pt);\n'
        '  \\fill (6,\\py) circle (1.5pt);\n'
        '}\n'
        '\\node[below] at (3,-0.15) {Chiều dài ($x + %s$ cọc)};\n'
        '\\node[left] at (-0.15,1.5) {Rộng ($x$ cọc)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % k_diff

    noidungcauhoi = ('Người ta dùng các chiếc cọc để rào một mảnh vườn hình chữ nhật sao cho mỗi góc vườn đều có một chiếc cọc và hai cọc liên tiếp cắm cách nhau $%s\\text{ m}$. Biết số cọc dùng để rào hết chiều dài nhiều hơn số cọc dùng để rào hết chiều rộng là $%s$ chiếc. Gọi $x$ là số cọc dùng để rào hết chiều rộng ($x \\ge 2$):\n%s\nXét tính đúng sai của các khẳng định sau:'
                     % (fmt_num(d_step), k_diff, tikz_str))

    list_nb_da_1 = [
        '\\True Chiều rộng của mảnh vườn biểu diễn theo $x$ là $%s(x - 1)\\text{ (m)}$' % fmt_num(d_step),
        'Chiều rộng của mảnh vườn biểu diễn theo $x$ là $%sx\\text{ (m)}$' % fmt_num(d_step)
    ]
    loigiai_nb_1 = ('Vì có $x$ cọc ở cả hai đầu chiều rộng nên có $x - 1$ khoảng, suy ra chiều rộng là $%s(x - 1)\\text{ m}$.' % fmt_num(d_step))

    list_th_da_1 = [
        '\\True Chiều dài của mảnh vườn biểu diễn theo $x$ là $%s(x + %s)\\text{ (m)}$' % (fmt_num(d_step), k_diff - 1),
        'Chiều dài của mảnh vườn biểu diễn theo $x$ là $%s(x + %s)\\text{ (m)}$' % (fmt_num(d_step), k_diff)
    ]
    loigiai_th_1 = ('Số cọc ở chiều dài là $x + %s$ nên có $(x + %s) - 1 = x + %s$ khoảng, suy ra chiều dài là $%s(x + %s)\\text{ m}$.'
                    % (k_diff, k_diff, k_diff - 1, fmt_num(d_step), k_diff - 1))

    w_s = dict(s_dict); w_s[0] = -s_dict[0]
    list_vd_da_1 = [
        '\\True Đa thức biểu thị diện tích mảnh vườn là $S(x) = %s\\text{ (m}^2\\text{)}$' % fmt_poly(s_dict),
        'Đa thức biểu thị diện tích mảnh vườn là $S(x) = %s\\text{ (m}^2\\text{)}$' % fmt_poly(w_s)
    ]
    loigiai_vd_1 = ('Diện tích mảnh vườn là $S(x) = %s(x - 1)(x + %s) = %s(%s) = %s\\text{ (m}^2\\text{)}$.'
                    % (fmt_num(d2), k_diff - 1, fmt_num(d2), fmt_poly(s_inner), fmt_poly(s_dict)))

    list_vdc_da_1 = [
        '\\True Nếu chiều rộng dùng $%s$ cọc ($x = %s$) thì diện tích mảnh vườn bằng $%s\\text{ m}^2$' % (x0, x0, fmt_num(area_x0)),
        'Nếu chiều rộng dùng $%s$ cọc ($x = %s$) thì diện tích mảnh vườn bằng $%s\\text{ m}^2$' % (x0, x0, fmt_num(area_x0 + 2))
    ]
    loigiai_vdc_1 = ('Khi $x = %s$, chiều rộng là $%s\\text{ m}$ và chiều dài là $%s\\text{ m}$, nên diện tích là $%s \\cdot %s = %s\\text{ m}^2$.'
                     % (x0, fmt_num(w_x0), fmt_num(l_x0), fmt_num(w_x0), fmt_num(l_x0), fmt_num(area_x0)))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(nb_da_1) + '}\n'
               '{' + str(th_da_1) + '}\n'
               '{' + str(vd_da_1) + '}\n'
               '{' + str(vdc_da_1) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(loigiai_nb_1) + '\n'
               '\\item ' + str(loigiai_th_1) + '\n'
               '\\item ' + str(loigiai_vd_1) + '\n'
               '\\item ' + str(loigiai_vdc_1) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
