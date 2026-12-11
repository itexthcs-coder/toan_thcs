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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D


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

def bt_dang6_p3_b5_c7_ds7(self):
    # Dạng 6: Đọc bảng đặt tính chia đa thức theo cột dọc, tìm m.n
    b1 = 1
    b0 = random.choice([-3, -2, 2, 3])
    q2 = random.choice([2, 3])
    q1 = random.choice([-4, -3, 2, 3, 4])
    q0 = random.choice([-3, -2, 2, 3])
    b_dict = {1: b1, 0: b0}
    q_dict = {2: q2, 1: q1, 0: q0}
    a_dict = mul_poly_dicts(b_dict, q_dict)

    p1 = mul_poly_dicts({2: q2}, b_dict)
    rem1 = add_poly_dicts(a_dict, p1, sign=-1)
    while rem1.get(2, 0) == 0 or rem1.get(1, 0) == 0:
        q1 += 1
        q_dict[1] = q1
        a_dict = mul_poly_dicts(b_dict, q_dict)
        rem1 = add_poly_dicts(a_dict, p1, sign=-1)
    p2 = mul_poly_dicts({1: q1}, b_dict)
    rem2 = add_poly_dicts(rem1, p2, sign=-1)
    while rem2.get(1, 0) == 0:
        q0 += 1
        q_dict[0] = q0
        a_dict = mul_poly_dicts(b_dict, q_dict)
        rem1 = add_poly_dicts(a_dict, p1, sign=-1)
        rem2 = add_poly_dicts(rem1, p2, sign=-1)

    m_val = rem1[2]
    n_val = q0
    kq = m_val * n_val
    kq_str = str(kq)

    q_disp = '%sx^2 %s + n' % (q2, ('+ %sx' % q1) if q1 > 0 else ('- %sx' % abs(q1)))
    rem1_disp = 'mx^2 ' + fmt_poly({1: rem1.get(1, 0), 0: rem1.get(0, 0)})
    if not rem1_disp.split('mx^2 ')[1].startswith('-'):
        rem1_disp = 'mx^2 + ' + fmt_poly({1: rem1.get(1, 0), 0: rem1.get(0, 0)})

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
    ) % (fmt_poly(a_dict), fmt_poly(b_dict), fmt_poly(p1), q_disp,
         rem1_disp, fmt_poly(p2), fmt_poly(rem2))

    noidungcauhoi = ('Quan sát phép đặt tính chia hết dưới đây (với $m, n$ là các hệ số còn thiếu):\n%s\nTính giá trị tích $m \\cdot n$.' % tab_tex)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Lấy $%s$ trừ đi $%s$: hệ số của $x^2$ là $m = %s - (%s) = %s$.\\\\\n'
               'Ở bước cuối, hạng tử tự do của thương là $n = (%s) : x = %s$.\\\\\n'
               'Vậy $m \\cdot n = (%s) \\cdot (%s) = %s$.'
               % (fmt_poly(a_dict), fmt_poly(p1), a_dict.get(2, 0), p1.get(2, 0), m_val,
                  fmt_poly([(rem2[1], 1)]), n_val, m_val, n_val, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
