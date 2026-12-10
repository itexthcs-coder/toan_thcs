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

def bt_dang17_p3_b4_c7_ds7(self):
    # Dạng 17: Ứng dụng Thực tế - Tìm số cọc rào vườn hình chữ nhật từ độ tăng diện tích
    d_step = Decimal('0.5')
    d2 = d_step * d_step # 0.25
    k_diff = random.choice([8, 12, 16, 20])
    x_ans = random.choice([12, 15, 18, 20, 24, 25])
    # Ban đầu: số cọc rộng x -> chiều rộng 0.5*(x - 1), chiều dài 0.5*(x + k - 1)
    # Nếu tăng thêm 1 cọc ở mỗi chiều -> chiều rộng 0.5*x, chiều dài 0.5*(x + k)
    # Diện tích tăng thêm: 0.25*(x*(x + k) - (x - 1)*(x + k - 1)) = 0.25*(2x + k - 1) = d_area
    # Chọn d_area sao cho đẹp (nhân với 4 là số nguyên):
    s_old_inner = mul_poly_dicts({1: 1, 0: -1}, {1: 1, 0: k_diff - 1})
    s_new_inner = mul_poly_dicts({1: 1}, {1: 1, 0: k_diff})
    diff_inner = add_poly_dicts(s_new_inner, s_old_inner, sign=-1) # 2x + k - 1
    d_area = d2 * Decimal(eval_poly(diff_inner, x_ans))
    # Kiểm tra độ dài d_area không quan trọng (vì đáp án là x_ans nguyên <= 25!)
    kq_str = str(x_ans)

    noidungcauhoi = ('Người ta dùng các chiếc cọc cắm dọc theo chu vi một mảnh vườn hình chữ nhật (mỗi góc vườn đều có cọc), hai cọc liên tiếp cách nhau $0,5\\text{ m}$. Biết số cọc rào hết chiều dài nhiều hơn số cọc rào hết chiều rộng là $%s$ chiếc. Nếu tăng thêm $1$ khoảng cọc ở cả chiều dài và chiều rộng (tức là số cọc mỗi chiều tăng thêm $1$ chiếc) thì diện tích mảnh vườn tăng thêm $%s\\text{ m}^2$. Hỏi ban đầu cần dùng bao nhiêu chiếc cọc để rào hết một chiều rộng của mảnh vườn?'
                     % (k_diff, fmt_num(d_area)))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Gọi $x$ là số cọc dùng để rào hết chiều rộng ban đầu ($x \\ge 2$).\\\\\n'
               'Chiều rộng và chiều dài ban đầu lần lượt là $0,5(x - 1)\\text{ m}$ và $0,5(x + %s)\\text{ m}$, nên diện tích ban đầu là $0,25(%s)\\text{ m}^2$.\\\\\n'
               'Khi tăng thêm $1$ khoảng ở mỗi chiều, kích thước mới là $0,5x\\text{ m}$ và $0,5(x + %s)\\text{ m}$, nên diện tích mới là $0,25(%s)\\text{ m}^2$.\\\\\n'
               'Theo đề bài: $0,25[(%s) - (%s)] = %s \\Leftrightarrow %s = %s \\Leftrightarrow 2x = %s \\Leftrightarrow x = %s$.'
               % (k_diff - 1, fmt_poly(s_old_inner), k_diff, fmt_poly(s_new_inner),
                  fmt_poly(s_new_inner), fmt_poly(s_old_inner), fmt_num(d_area),
                  fmt_poly(diff_inner), 4 * d_area, 4 * d_area - (k_diff - 1), kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
