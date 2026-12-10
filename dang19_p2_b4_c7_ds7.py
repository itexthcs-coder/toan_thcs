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

def bt_dang19_p2_b4_c7_ds7(self):
    # Dạng 19: Lập đa thức biểu thị diện tích lối đi bao quanh hồ bơi hình chữ nhật
    la = random.choice([2, 3])
    lb = random.choice([4, 6])
    wa = random.choice([1, 2])
    wb = random.choice([2, 3])
    w_path = random.choice([1, 2])

    # Hồ bơi dài (la*x + lb), rộng (wa*x + wb)
    # Toàn khu có lối đi rộng w_path ở bốn phía -> dài (la*x + lb + 2w), rộng (wa*x + wb + 2w)
    two_w = 2 * w_path
    s_pool = mul_poly_dicts({1: la, 0: lb}, {1: wa, 0: wb})
    s_total = mul_poly_dicts({1: la, 0: lb + two_w}, {1: wa, 0: wb + two_w})
    s_path = add_poly_dicts(s_total, s_pool, sign=-1)

    x_val = random.choice([4, 5, 6])
    path_area_val = eval_poly(s_path, x_val)

    tikz_str = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6.4,3.8);\n'
        '\\draw[line width=1pt] (0.8,0.8) rectangle (5.6,3.0);\n'
        '\\draw[line width=1pt, dashed] (0,1.9)--(0.8,1.9);\n'
        '\\draw[line width=1pt, dashed] (3.2,0)--(3.2,0.8);\n'
        '\\node at (3.2,1.9) {Hồ bơi};\n'
        '\\node[above] at (3.2,3.0) {$%sx + %s$};\n'
        '\\node[right] at (5.6,1.9) {$%sx + %s$};\n'
        '\\node[above] at (0.4,1.9) {$%s$};\n'
        '\\node[right] at (3.2,0.4) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (la, lb, wa, wb, w_path, w_path)

    noidungcauhoi = ('Một hồ bơi hình chữ nhật có chiều dài là $(%sx + %s)\\text{ m}$ và chiều rộng là $(%sx + %s)\\text{ m}$ ($x > 0$). Bao quanh bên ngoài hồ bơi là một lối đi có bề rộng đều bằng $%s\\text{ m}$ như hình vẽ:\n%s\nXét tính đúng sai của các khẳng định sau:'
                     % (la, lb, wa, wb, w_path, tikz_str))

    w_pool = dict(s_pool); w_pool[1] = s_pool[1] + 2
    list_nb_da_1 = [
        '\\True Diện tích mặt hồ bơi là $S_{\\text{hồ}}(x) = %s\\text{ (m}^2\\text{)}$' % fmt_poly(s_pool),
        'Diện tích mặt hồ bơi là $S_{\\text{hồ}}(x) = %s\\text{ (m}^2\\text{)}$' % fmt_poly(w_pool)
    ]
    loigiai_nb_1 = ('Diện tích hồ bơi là $S_{\\text{hồ}}(x) = (%sx + %s)(%sx + %s) = %s\\text{ (m}^2\\text{)}$.'
                    % (la, lb, wa, wb, fmt_poly(s_pool)))

    list_th_da_1 = [
        '\\True Chiều dài và chiều rộng của cả khu vực (gồm hồ bơi và lối đi) lần lượt là $(%sx + %s)\\text{ m}$ và $(%sx + %s)\\text{ m}$' % (la, lb + two_w, wa, wb + two_w),
        'Chiều dài và chiều rộng của cả khu vực (gồm hồ bơi và lối đi) lần lượt là $(%sx + %s)\\text{ m}$ và $(%sx + %s)\\text{ m}$' % (la, lb + w_path, wa, wb + w_path)
    ]
    loigiai_th_1 = ('Vì lối đi rộng $%s\\text{ m}$ ở cả hai đầu mỗi chiều nên cộng thêm $2 \\cdot %s = %s\\text{ m}$ vào mỗi kích thước, được chiều dài $(%sx + %s)\\text{ m}$ và chiều rộng $(%sx + %s)\\text{ m}$.'
                    % (w_path, w_path, two_w, la, lb + two_w, wa, wb + two_w))

    list_vd_da_1 = [
        '\\True Đa thức biểu thị diện tích phần lối đi là một đa thức bậc nhất $S_{\\text{lối đi}}(x) = %s\\text{ (m}^2\\text{)}$' % fmt_poly(s_path),
        'Đa thức biểu thị diện tích phần lối đi là một đa thức bậc hai có hệ số cao nhất là $%s$' % (2 * la * wa)
    ]
    loigiai_vd_1 = ('Ta có $S_{\\text{tổng}}(x) = %s$. Do đó $S_{\\text{lối đi}}(x) = S_{\\text{tổng}}(x) - S_{\\text{hồ}}(x) = %s\\text{ (m}^2\\text{)}$ (bậc nhất).'
                    % (fmt_poly(s_total), fmt_poly(s_path)))

    list_vdc_da_1 = [
        '\\True Khi $x = %s\\text{ m}$, diện tích phần lối đi là $%s\\text{ m}^2$' % (x_val, path_area_val),
        'Khi $x = %s\\text{ m}$, diện tích phần lối đi là $%s\\text{ m}^2$' % (x_val, path_area_val + 8)
    ]
    loigiai_vdc_1 = ('Thay $x = %s$ vào $S_{\\text{lối đi}}(x) = %s$, ta được $%s\\text{ m}^2$.' % (x_val, fmt_poly(s_path), path_area_val))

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
