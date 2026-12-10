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

def bt_dang20_p2_b4_c7_ds7(self):
    # Dạng 20: Bài toán kinh tế - Doanh thu bán hàng khi thay đổi giá bán và sản lượng theo biến x
    configs = [
        (50, 2, 120, 3, 5),
        (40, 2, 100, 4, 4),
        (60, 5, 80, 2, 6),
        (30, 3, 90, 5, 3),
    ]
    p0, a, q0, b, x0 = random.choice(configs)
    # Đơn giá mới: (p0 + a*x) nghìn đồng; Sản lượng mới: (q0 - b*x) sản phẩm
    p_dict = {1: a, 0: p0}
    q_dict = {1: -b, 0: q0}
    r_dict = mul_poly_dicts(p_dict, q_dict)
    r0 = p0 * q0
    r_x0 = eval_poly(r_dict, x0)

    noidungcauhoi = ('Một cửa hàng bán một loại sản phẩm với giá ban đầu là $%s$ nghìn đồng/sản phẩm thì mỗi ngày bán được $%s$ sản phẩm. Chủ cửa hàng ước tính rằng nếu tăng giá bán thêm $%sx$ nghìn đồng/sản phẩm ($x \\in \\mathbb{N}^*$) thì số lượng sản phẩm bán ra mỗi ngày sẽ giảm đi $%sx$ sản phẩm. Xét tính đúng sai của các khẳng định sau:'
                     % (p0, q0, a, b))

    list_nb_da_1 = [
        '\\True Giá bán mới và số sản phẩm bán được mỗi ngày lần lượt là $(%s)$ nghìn đồng và $(%s)$ sản phẩm' % (fmt_poly(p_dict), fmt_poly(q_dict)),
        'Giá bán mới và số sản phẩm bán được mỗi ngày lần lượt là $(%s)$ nghìn đồng và $(%s)$ sản phẩm' % (fmt_poly(p_dict), fmt_poly({1: b, 0: q0}))
    ]
    loigiai_nb_1 = ('Khi tăng giá thêm $%sx$ nghìn đồng thì giá mới là $%s$ nghìn đồng; số lượng giảm đi $%sx$ nên còn $%s$ sản phẩm.'
                    % (a, fmt_poly(p_dict), b, fmt_poly(q_dict)))

    w_r = dict(r_dict); w_r[1] = -r_dict[1]
    list_th_da_1 = [
        '\\True Đa thức biểu thị doanh thu mỗi ngày (nghìn đồng) là $R(x) = %s$' % fmt_poly(r_dict),
        'Đa thức biểu thị doanh thu mỗi ngày (nghìn đồng) là $R(x) = %s$' % fmt_poly(w_r)
    ]
    loigiai_th_1 = ('Doanh thu bằng tích của đơn giá và số lượng sản phẩm: $R(x) = (%s)(%s) = %s$.'
                    % (fmt_poly(p_dict), fmt_poly(q_dict), fmt_poly(r_dict)))

    c1_r = r_dict.get(1, 0)
    list_vd_da_1 = [
        '\\True Đa thức $R(x)$ có bậc bằng $2$ và hệ số của $x$ bằng $%s$' % c1_r,
        'Đa thức $R(x)$ có bậc bằng $2$ và hệ số của $x$ bằng $%s$' % (c1_r + 20)
    ]
    loigiai_vd_1 = ('Từ dạng thu gọn $R(x) = %s$, đa thức có bậc là $2$ và hệ số của $x$ là $%s$.' % (fmt_poly(r_dict), c1_r))

    diff_rev = r_x0 - r0
    if diff_rev > 0:
        list_vdc_da_1 = [
            '\\True Khi $x = %s$, doanh thu đạt $%s$ nghìn đồng và tăng thêm $%s$ nghìn đồng so với ban đầu' % (x0, r_x0, diff_rev),
            'Khi $x = %s$, doanh thu đạt $%s$ nghìn đồng và giảm đi so với ban đầu' % (x0, r_x0)
        ]
        loigiai_vdc_1 = ('Doanh thu ban đầu là $R(0) = %s \\cdot %s = %s$ nghìn đồng. Khi $x = %s$, $R(%s) = %s$, tăng thêm $%s$ nghìn đồng.'
                         % (p0, q0, r0, x0, x0, r_x0, diff_rev))
    else:
        list_vdc_da_1 = [
            '\\True Khi $x = %s$, doanh thu đạt $%s$ nghìn đồng và không cao hơn doanh thu ban đầu' % (x0, r_x0),
            'Khi $x = %s$, doanh thu đạt $%s$ nghìn đồng và tăng thêm $%s$ nghìn đồng so với ban đầu' % (x0, r_x0, abs(diff_rev) + 100)
        ]
        loigiai_vdc_1 = ('Doanh thu ban đầu là $R(0) = %s$ nghìn đồng. Khi $x = %s$, $R(%s) = %s$ nghìn đồng ($\\le R(0)$).'
                         % (r0, x0, x0, r_x0))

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
