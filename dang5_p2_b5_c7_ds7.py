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

def bt_dang5_p2_b5_c7_ds7(self):
    # Dạng 5: Phân tích bảng đặt tính chia đa thức theo cột dọc (có thể có dư)
    b1 = 1
    b0 = random.choice([-3, -2, 2, 3])
    q2 = random.choice([2, 3])
    q1 = random.choice([-4, -3, 2, 3, 4])
    q0 = random.choice([-3, -2, 2, 3])
    r0 = random.choice([0, 4, -5, 7])

    b_dict = {1: b1, 0: b0}
    q_dict = {2: q2, 1: q1, 0: q0}
    a_dict = add_poly_dicts(mul_poly_dicts(b_dict, q_dict), {0: r0} if r0 != 0 else {}, sign=1)

    p1 = mul_poly_dicts({2: q2}, b_dict)
    rem1 = add_poly_dicts(a_dict, p1, sign=-1)
    while rem1.get(2, 0) == 0 or rem1.get(1, 0) == 0:
        q1 += 1
        q_dict[1] = q1
        a_dict = add_poly_dicts(mul_poly_dicts(b_dict, q_dict), {0: r0} if r0 != 0 else {}, sign=1)
        rem1 = add_poly_dicts(a_dict, p1, sign=-1)
    p2 = mul_poly_dicts({1: q1}, b_dict)
    rem2 = add_poly_dicts(rem1, p2, sign=-1)
    while rem2.get(1, 0) == 0:
        q0 += 1
        q_dict[0] = q0
        a_dict = add_poly_dicts(mul_poly_dicts(b_dict, q_dict), {0: r0} if r0 != 0 else {}, sign=1)
        rem1 = add_poly_dicts(a_dict, p1, sign=-1)
        rem2 = add_poly_dicts(rem1, p2, sign=-1)

    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{l|l}\n'
        '$%s$ & $%s$ \\\\ \\cline{2-2}\n'
        '$-\\,(%s)$ & $%s$ \\\\ \\cline{1-1}\n'
        '$%s$ & \\\\ \n'
        '$-\\,(%s)$ & \\\\ \\cline{1-1}\n'
        '$%s$ & \n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (fmt_poly(a_dict), fmt_poly(b_dict), fmt_poly(p1), fmt_poly(q_dict),
         fmt_poly(rem1), fmt_poly(p2), fmt_poly(rem2))

    noidungcauhoi = ('Quan sát các bước đầu của phép đặt tính chia đa thức $A(x)$ cho $B(x)$ dưới đây:\n%s\nXét tính đúng sai của các khẳng định sau:' % tab_tex)

    list_nb_da_1 = [
        '\\True Đa thức bị chia là $A(x) = %s$ và đa thức chia là $B(x) = %s$' % (fmt_poly(a_dict), fmt_poly(b_dict)),
        'Đa thức bị chia là $A(x) = %s$ và đa thức chia là $B(x) = %s$' % (fmt_poly(b_dict), fmt_poly(a_dict))
    ]
    loigiai_nb_1 = ('Cột bên trái là đa thức bị chia $A(x) = %s$, cột bên phải là đa thức chia $B(x) = %s$.' % (fmt_poly(a_dict), fmt_poly(b_dict)))

    w_rem1 = dict(rem1); w_rem1[2] = -rem1[2]
    list_th_da_1 = [
        '\\True Đa thức dư thứ nhất là $%s$' % fmt_poly(rem1),
        'Đa thức dư thứ nhất là $%s$' % fmt_poly(w_rem1)
    ]
    loigiai_th_1 = ('Lấy $A(x)$ trừ đi $(%s) = %s \\cdot (%s)$, ta được dư thứ nhất là $%s$.'
                    % (fmt_poly(p1), fmt_poly([(q2, 2)]), fmt_poly(b_dict), fmt_poly(rem1)))

    list_vd_da_1 = [
        '\\True Khi thực hiện hết phép chia, đa thức thương là $Q(x) = %s$' % fmt_poly(q_dict),
        'Khi thực hiện hết phép chia, đa thức thương là $Q(x) = %s$' % fmt_poly({2: q2, 1: q1, 0: -q0})
    ]
    loigiai_vd_1 = ('Hạng tử cuối của thương là $(%s) : x = %s$, nên đa thức thương là $Q(x) = %s$.'
                    % (fmt_poly([(rem2[1], 1)]), q0, fmt_poly(q_dict)))

    if r0 == 0:
        list_vdc_da_1 = [
            '\\True Đây là phép chia hết với dư cuối cùng bằng $0$',
            'Đây là phép chia có dư với dư cuối cùng bằng $%s$' % (b0 * q0)
        ]
        loigiai_vdc_1 = ('Lấy $(%s)$ trừ đi $%s \\cdot (%s)$ ta được dư cuối cùng bằng $0$, nên đây là phép chia hết.'
                         % (fmt_poly(rem2), fmt_factor(str(q0)), fmt_poly(b_dict)))
    else:
        list_vdc_da_1 = [
            '\\True Đây là phép chia có dư với số dư cuối cùng bằng $%s$' % r0,
            'Đây là phép chia hết với số dư cuối cùng bằng $0$'
        ]
        loigiai_vdc_1 = ('Lấy $(%s)$ trừ đi $%s \\cdot (%s) = %s$, ta được dư cuối cùng bằng $%s \\neq 0$.'
                         % (fmt_poly(rem2), fmt_factor(str(q0)), fmt_poly(b_dict), fmt_poly(mul_poly_dicts({0: q0}, b_dict)), r0))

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
