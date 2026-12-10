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

def bt_dang14_p2_b4_c7_ds7(self):
    # Dạng 14: Chứng minh tính chia hết của biểu thức chứa phép nhân đa thức với mọi số nguyên n
    # A(n) = (n + p)*(n + q) - (n - r)*(n + s)
    # Chọn sao cho hệ số của n là k (bội chia hết), hằng số pq + rs cũng là bội của k!
    configs = [
        (3, 5, 1, 4, 5, 19),   # (n+3)(n+5) - (n-1)(n+4) = (8n+15) - (3n-4) = 5n + 19? Wait choose exact divisible!
    ]
    # Let's generate cleanly: (n+p)(n+q) - (n+r)(n+s) = (p+q-r-s)n + (pq - rs)
    # Pick k in [3, 4, 5, 6]
    while True:
        k = random.choice([3, 4, 5, 6])
        p = random.randint(2, 6)
        q = random.randint(2, 6)
        r = random.randint(-5, -1)
        s = p + q - r - k # so (p + q) - (r + s) = k!
        c0 = p * q - r * s
        if s != 0 and p != q and r != s and c0 != 0 and c0 % k == 0:
            break
    t_quot = c0 // k
    p1 = {1: 1, 0: p}; q1 = {1: 1, 0: q}
    p2 = {1: 1, 0: r}; q2 = {1: 1, 0: s}
    exp1 = mul_poly_dicts(p1, q1)
    exp2 = mul_poly_dicts(p2, q2)
    diff = add_poly_dicts(exp1, exp2, sign=-1)

    def fmt_n(d):
        return fmt_poly(d).replace('x', 'n')

    noidungcauhoi = ('Cho biểu thức $A = (%s)(%s) - (%s)(%s)$ với $n \\in \\mathbb{Z}$. Xét tính đúng sai của các khẳng định sau:'
                     % (fmt_n(p1), fmt_n(q1), fmt_n(p2), fmt_n(q2)))

    w_exp1 = dict(exp1); w_exp1[0] = -exp1[0]
    list_nb_da_1 = [
        '\\True Khai triển tích thứ nhất ta được $(%s)(%s) = %s$' % (fmt_n(p1), fmt_n(q1), fmt_n(exp1)),
        'Khai triển tích thứ nhất ta được $(%s)(%s) = %s$' % (fmt_n(p1), fmt_n(q1), fmt_n(w_exp1))
    ]
    loigiai_nb_1 = ('Nhân hai đa thức theo biến $n$: $(%s)(%s) = %s$.' % (fmt_n(p1), fmt_n(q1), fmt_n(exp1)))

    list_th_da_1 = [
        '\\True Sau khi rút gọn, biểu thức trở thành $A = %s$' % fmt_n(diff),
        'Sau khi rút gọn, biểu thức trở thành $A = %s$' % fmt_n({1: k, 0: -c0})
    ]
    loigiai_th_1 = ('Ta có $(%s)(%s) = %s$, suy ra $A = (%s) - (%s) = %s$.'
                    % (fmt_n(p2), fmt_n(q2), fmt_n(exp2), fmt_n(exp1), fmt_n(exp2), fmt_n(diff)))

    w_k = k + 2
    list_vd_da_1 = [
        '\\True Với mọi số nguyên $n$, giá trị của $A$ luôn chia hết cho $%s$' % k,
        'Với mọi số nguyên $n$, giá trị của $A$ luôn chia hết cho $%s$' % w_k
    ]
    loigiai_vd_1 = ('Ta viết $A = %s = %s(%s)$, vì $n \\in \\mathbb{Z}$ nên $A$ luôn chia hết cho $%s$.'
                    % (fmt_n(diff), k, fmt_n({1: 1, 0: t_quot}), k))

    n0 = random.choice([2, 3, 4])
    val_n0 = k * (n0 + t_quot)
    list_vdc_da_1 = [
        '\\True Khi $n = %s$, giá trị của biểu thức là $A = %s$' % (n0, val_n0),
        'Khi $n = %s$, giá trị của biểu thức là $A = %s$' % (n0, val_n0 + k)
    ]
    loigiai_vdc_1 = ('Thay $n = %s$ vào $A = %s$, ta được $A = %s \\cdot %s %s = %s$.'
                     % (n0, fmt_n(diff), k, n0, ('+ %s' % c0) if c0 > 0 else ('- %s' % abs(c0)), val_n0))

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
