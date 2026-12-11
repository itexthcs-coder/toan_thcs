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

def fmt_poly(terms, var='x'):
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
            term_body = var if is_one else '%s%s' % (c_str, var)
        else:
            term_body = '%s^%s' % (var, deg) if is_one else '%s%s^%s' % (c_str, var, deg)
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

def bt_dang16_p2_b5_c7_ds7(self):
    # Dạng 16: Ứng dụng Hình học không gian - Tìm kích thước và diện tích toàn phần hình hộp chữ nhật (TikZ)
    a = random.choice([1, 2])
    b = random.choice([3, 4])
    # Ba kích thước: x, x + a, x + b => V(x) = x*(x+a)*(x+b) = x^3 + (a+b)x^2 + ab*x
    base_dict = mul_poly_dicts({1: 1, 0: a}, {1: 1, 0: b})
    vol_dict = mul_poly_dicts({1: 1}, base_dict)
    # Diện tích toàn phần: S = 2*(x(x+a) + (x+a)(x+b) + x(x+b))
    s_tp = add_poly_dicts(add_poly_dicts(mul_poly_dicts({1: 2}, {1: 1, 0: a}),
                                         mul_poly_dicts({0: 2}, base_dict), sign=1),
                          mul_poly_dicts({1: 2}, {1: 1, 0: b}), sign=1)
    x0 = random.choice([2, 3, 4])
    v_x0 = eval_poly(vol_dict, x0)

    tikz_str = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4,0);\n'
        '\\coordinate (C) at (5.2,1.1);\n'
        '\\coordinate (D) at (1.2,1.1);\n'
        '\\coordinate (A1) at (0,2.2);\n'
        '\\coordinate (B1) at (4,2.2);\n'
        '\\coordinate (C1) at (5.2,3.3);\n'
        '\\coordinate (D1) at (1.2,3.3);\n'
        '\\draw[line width=1pt] (A)--(B)--(B1)--(A1)--cycle;\n'
        '\\draw[line width=1pt] (B)--(C)--(C1)--(B1);\n'
        '\\draw[line width=1pt] (A1)--(D1)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(D)--(C);\n'
        '\\draw[line width=1pt, dashed] (D)--(D1);\n'
        '\\node[left] at (0,1.1) {$x + %s$};\n'
        '\\node[below] at (2,0) {$?$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % b

    noidungcauhoi = ('Một hình hộp chữ nhật có thể tích biểu thị bởi đa thức $V(x) = %s\\text{ (cm}^3\\text{)}$ ($x > 0$). Biết một cạnh đáy bằng $x\\text{ cm}$ và chiều cao của hình hộp bằng $(x + %s)\\text{ cm}$ như hình vẽ:\n%s\nXét tính đúng sai của các khẳng định sau:'
                     % (fmt_poly(vol_dict), b, tikz_str))

    list_nb_da_1 = [
        '\\True Diện tích mặt đáy (khi chia thể tích $V(x)$ cho chiều cao $x + %s$) là $S_{\\text{đáy}}(x) = %s\\text{ (cm}^2\\text{)}$' % (b, fmt_poly(mul_poly_dicts({1: 1}, {1: 1, 0: a}))),
        'Diện tích mặt đáy (khi chia thể tích $V(x)$ cho chiều cao $x + %s$) là $S_{\\text{đáy}}(x) = %s\\text{ (cm}^2\\text{)}$' % (b, fmt_poly({2: 1, 1: -a}))
    ]
    loigiai_nb_1 = ('Chia đa thức $V(x)$ cho $(x + %s)$, ta được diện tích đáy là $S_{\\text{đáy}}(x) = %s\\text{ (cm}^2\\text{)}$.'
                    % (b, fmt_poly(mul_poly_dicts({1: 1}, {1: 1, 0: a}))))

    list_th_da_1 = [
        '\\True Cạnh đáy còn lại của hình hộp chữ nhật bằng $(x + %s)\\text{ cm}$' % a,
        'Cạnh đáy còn lại của hình hộp chữ nhật bằng $(x + %s)\\text{ cm}$' % (a + b)
    ]
    loigiai_th_1 = ('Chia diện tích đáy $(%s)$ cho cạnh đáy $x$, ta được cạnh đáy còn lại là $(x + %s)\\text{ cm}$.'
                    % (fmt_poly(mul_poly_dicts({1: 1}, {1: 1, 0: a})), a))

    w_stp = dict(s_tp); w_stp[1] = s_tp[1] + 4
    list_vd_da_1 = [
        '\\True Đa thức biểu thị diện tích toàn phần của hình hộp chữ nhật là $S_{\\text{tp}}(x) = %s\\text{ (cm}^2\\text{)}$' % fmt_poly(s_tp),
        'Đa thức biểu thị diện tích toàn phần của hình hộp chữ nhật là $S_{\\text{tp}}(x) = %s\\text{ (cm}^2\\text{)}$' % fmt_poly(w_stp)
    ]
    loigiai_vd_1 = ('Diện tích toàn phần là $2[x(x + %s) + (x + %s)(x + %s) + x(x + %s)] = %s\\text{ (cm}^2\\text{)}$.'
                    % (a, a, b, b, fmt_poly(s_tp)))

    list_vdc_da_1 = [
        '\\True Khi $x = %s\\text{ cm}$, thể tích của hình hộp chữ nhật bằng $%s\\text{ cm}^3$' % (x0, v_x0),
        'Khi $x = %s\\text{ cm}$, thể tích của hình hộp chữ nhật bằng $%s\\text{ cm}^3$' % (x0, v_x0 + 12)
    ]
    loigiai_vdc_1 = ('Thay $x = %s$ vào $V(x)$, ta được $V(%s) = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.' % (x0, x0, x0, x0 + a, x0 + b, v_x0))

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
