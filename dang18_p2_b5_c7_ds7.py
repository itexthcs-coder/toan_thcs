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

def bt_dang18_p2_b5_c7_ds7(self):
    # Dạng 18: Ứng dụng Thực tế - Tính cước taxi theo đa thức bậc nhất (Bài 7.42)
    configs = [
        (8000, 11000, Decimal('0.5'), 9),
        (10000, 12000, Decimal('0.5'), 8),
        (9000, 14000, Decimal('0.5'), 10),
    ]
    p0, r, d0, x_km = random.choice(configs)
    # T(x) = p0 + r*(x - 0.5) = r*x + (p0 - 0.5*r) (đồng)
    # Hay viết theo nghìn đồng cho gọn: p0_k = p0//1000, r_k = r//1000
    p0_k = p0 // 1000
    r_k = r // 1000
    c0_k = Decimal(p0_k) - d0 * Decimal(r_k)
    t_dict = {1: Decimal(r_k), 0: c0_k}
    t_val_k = Decimal(r_k) * Decimal(x_km) + c0_k

    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        '\\textbf{Chặng hành trình} & \\textbf{Giá cước (nghìn đồng)} \\\\ \n'
        '\\hline\n'
        '$%s\\text{ km}$ đầu tiên & $%s$ \\\\ \n'
        '\\hline\n'
        'Mỗi $\\text{km}$ tiếp theo & $%s$ \\\\ \n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (fmt_num(d0), p0_k, r_k)

    noidungcauhoi = ('Một hãng taxi quy định bảng giá cước như sau:\n%s\nGiả sử một người thuê xe đi quãng đường $x\\text{ km}$ ($x > %s$). Xét tính đúng sai của các khẳng định sau:'
                     % (tab_tex, fmt_num(d0)))

    list_nb_da_1 = [
        '\\True Số tiền phải trả (nghìn đồng) được biểu thị bởi đa thức bậc nhất $T(x) = %s$' % fmt_poly(t_dict),
        'Số tiền phải trả (nghìn đồng) được biểu thị bởi đa thức bậc nhất $T(x) = %sx + %s$' % (r_k, p0_k)
    ]
    loigiai_nb_1 = ('Sau $%s\\text{ km}$ đầu, quãng đường còn lại là $(x - %s)\\text{ km}$, nên tổng tiền là $T(x) = %s + %s(x - %s) = %s$ (nghìn đồng).'
                    % (fmt_num(d0), fmt_num(d0), p0_k, r_k, fmt_num(d0), fmt_poly(t_dict)))

    list_th_da_1 = [
        '\\True Đa thức $T(x)$ có hệ số cao nhất là $%s$ và hệ số tự do là $%s$' % (r_k, fmt_num(c0_k)),
        'Đa thức $T(x)$ có hệ số cao nhất là $%s$ và hệ số tự do là $%s$' % (r_k, p0_k)
    ]
    loigiai_th_1 = ('Từ $T(x) = %s$, hệ số cao nhất là $%s$ và hệ số tự do là $%s$.' % (fmt_poly(t_dict), r_k, fmt_num(c0_k)))

    list_vd_da_1 = [
        '\\True Giá trị $T(%s) = %s$ cho biết tổng số tiền đi $%s\\text{ km}$ là $%s$ nghìn đồng' % (x_km, fmt_num(t_val_k), x_km, fmt_num(t_val_k)),
        'Giá trị $T(%s) = %s$ cho biết tổng số tiền đi $%s\\text{ km}$ là $%s$ nghìn đồng' % (x_km, p0_k + r_k * x_km, x_km, p0_k + r_k * x_km)
    ]
    loigiai_vd_1 = ('Thay $x = %s$ vào $T(x)$ ta được $T(%s) = %s \\cdot %s + %s = %s$ nghìn đồng.'
                    % (x_km, x_km, r_k, x_km, fmt_num(c0_k), fmt_num(t_val_k)))

    list_vdc_da_1 = [
        '\\True Khi chia đa thức $T(x)$ cho đơn thức $x$, ta được thương là $%s$ và số dư bằng $%s$' % (r_k, fmt_num(c0_k)),
        'Đa thức $T(x)$ luôn chia hết cho đơn thức $x$'
    ]
    loigiai_vdc_1 = ('Vì $T(x) = x \\cdot %s + %s$ và bậc của $%s$ là $0 < 1$, nên chia $T(x)$ cho $x$ được thương $%s$ và dư $%s$.'
                     % (r_k, fmt_num(c0_k), fmt_num(c0_k), r_k, fmt_num(c0_k)))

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
