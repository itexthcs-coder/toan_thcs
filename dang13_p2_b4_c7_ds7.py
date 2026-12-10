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

def bt_dang13_p2_b4_c7_ds7(self):
    # Dạng 13: Biện luận tham số để tích hai đa thức khuyết một hạng tử cho trước
    a = random.choice([-4, -3, -2, 2, 3, 4])
    b = random.choice([-5, -3, -2, 2, 3, 5])
    # P(x) = x^2 + a*x + b; Q(x) = x + m
    # P(x)*Q(x) = x^3 + (a + m)x^2 + (a*m + b)x + b*m
    m_no_x2 = -a
    p_tex = fmt_poly({2: 1, 1: a, 0: b})
    sum_at_1 = eval_poly({2: 1, 1: a, 0: b}, 1) # P(1)
    # To make sum of coeffs = 0 when P(1) != 0, m = -1

    noidungcauhoi = ('Cho hai đa thức $P(x) = %s$ và $Q(x) = x + m$ (với $m$ là tham số). Xét tính đúng sai của các khẳng định sau:' % p_tex)

    a_sub = '(%s)' % a if a < 0 else str(a)
    list_nb_da_1 = [
        '\\True Trong tích $P(x) \\cdot Q(x)$, hệ số của $x^2$ biểu diễn theo $m$ là $m + %s$' % a_sub,
        'Trong tích $P(x) \\cdot Q(x)$, hệ số của $x^2$ biểu diễn theo $m$ là $m - %s$' % a_sub
    ]
    loigiai_nb_1 = ('Hạng tử chứa $x^2$ trong tích là $x^2 \\cdot m + %s \\cdot x = (m + %s)x^2$.' % (fmt_factor(fmt_poly([(a, 1)])), a_sub))

    list_th_da_1 = [
        '\\True Để đa thức tích $P(x) \\cdot Q(x)$ không chứa hạng tử bậc hai (hệ số của $x^2$ bằng $0$) thì $m = %s$' % m_no_x2,
        'Để đa thức tích $P(x) \\cdot Q(x)$ không chứa hạng tử bậc hai thì $m = %s$' % a
    ]
    loigiai_th_1 = ('Cho hệ số của $x^2$ bằng $0$: $m + %s = 0 \\Leftrightarrow m = %s$.' % (a_sub, m_no_x2))

    res_at_m = mul_poly_dicts({2: 1, 1: a, 0: b}, {1: 1, 0: m_no_x2})
    list_vd_da_1 = [
        '\\True Khi $m = %s$, tích thu được là $P(x) \\cdot Q(x) = %s$' % (m_no_x2, fmt_poly(res_at_m)),
        'Khi $m = %s$, tích thu được là $P(x) \\cdot Q(x) = %s$' % (m_no_x2, fmt_poly({3: 1, 1: res_at_m.get(1, 0), 0: -res_at_m.get(0, 0)}))
    ]
    loigiai_vd_1 = ('Thay $m = %s$ vào và khai triển $(%s)(%s) = %s$.'
                    % (m_no_x2, p_tex, fmt_poly({1: 1, 0: m_no_x2}), fmt_poly(res_at_m)))

    if sum_at_1 != 0:
        list_vdc_da_1 = [
            '\\True Tổng các hệ số của đa thức $P(x) \\cdot Q(x)$ bằng $0$ khi $m = -1$',
            'Tổng các hệ số của đa thức $P(x) \\cdot Q(x)$ bằng $0$ khi $m = 1$'
        ]
        loigiai_vdc_1 = ('Tổng các hệ số của tích là $P(1) \\cdot Q(1) = (%s)(1 + m)$. Vì $P(1) = %s \\neq 0$ nên tổng hệ số bằng $0$ khi $1 + m = 0 \\Leftrightarrow m = -1$.' % (sum_at_1, sum_at_1))
    else:
        list_vdc_da_1 = [
            '\\True Với mọi giá trị của $m$, tổng các hệ số của đa thức $P(x) \\cdot Q(x)$ luôn bằng $0$',
            'Tổng các hệ số của đa thức $P(x) \\cdot Q(x)$ chỉ bằng $0$ khi $m = -1$'
        ]
        loigiai_vdc_1 = ('Vì $P(1) = 0$ nên tổng các hệ số $P(1) \\cdot Q(1) = 0 \\cdot (1 + m) = 0$ với mọi $m$.')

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
