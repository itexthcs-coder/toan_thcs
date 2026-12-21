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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def lcm2(a, b):
    return a * b // math.gcd(a, b)

def lcm3(a, b, c):
    return lcm2(lcm2(a, b), c)

def prime_factors_dict(n):
    d = {}
    p = 2
    temp = n
    while p * p <= temp:
        while temp % p == 0:
            d[p] = d.get(p, 0) + 1
            temp //= p
        p += 1
    if temp > 1:
        d[temp] = d.get(temp, 0) + 1
    return d

def fmt_pf(d):
    parts = []
    for p in sorted(d.keys()):
        e = d[p]
        if e == 1:
            parts.append(str(p))
        else:
            parts.append("%s^{%s}" % (p, e))
    return " \\cdot ".join(parts)

def bt_dang3_p2_b5_c2_ds6(self):
    pairs = [(18, 24), (24, 40), (30, 45), (18, 30), (20, 30), (24, 36)]
    a, b = random.choice(pairs)
    pfa = prime_factors_dict(a)
    pfb = prime_factors_dict(b)
    L = lcm2(a, b)
    pfl = prime_factors_dict(L)
    all_p = sorted(pfl.keys())
    p0 = all_p[0]
    e_max = pfl[p0]
    e_min = min(pfa.get(p0, 0), pfb.get(p0, 0))
    noidungcauhoi = "Xét việc tìm $\\text{BCNN}(%s, %s)$ bằng cách phân tích ra thừa số nguyên tố." % (a, b)
    list_nb = [
        ("\\True Phân tích số $%s$ ra thừa số nguyên tố ta được $%s$" % (a, fmt_pf(pfa)),
         "Chia liên tiếp cho các ước nguyên tố ta được $%s = %s$." % (a, fmt_pf(pfa))),
        ("Trong hai phân tích của $%s$ và $%s$, các thừa số nguyên tố chung và riêng chỉ gồm %s" % (a, b, ", ".join("$" + str(p) + "$" for p in all_p[:-1])),
         "Sai vì thừa số nguyên tố chung và riêng gồm đầy đủ %s." % (", ".join("$" + str(p) + "$" for p in all_p)))
    ]
    list_th = [
        ("\\True Số mũ lớn nhất của thừa số nguyên tố $%s$ trong hai phân tích là $%s$" % (p0, e_max),
         "Số mũ của $%s$ trong $%s$ và $%s$ lớn nhất bằng $%s$." % (p0, a, b, e_max)),
        ("Khi lập tích tìm $\\text{BCNN}(%s, %s)$, thừa số $%s$ được lấy với số mũ là $%s$" % (a, b, p0, e_min if e_min != e_max else e_max + 1),
         "Sai vì tìm $\\text{BCNN}$ phải lấy mỗi thừa số nguyên tố chung và riêng với số mũ lớn nhất là $%s$." % e_max)
    ]
    list_vd = [
        ("\\True Giá trị $\\text{BCNN}(%s, %s)$ viết dạng tích thừa số nguyên tố là $%s$" % (a, b, fmt_pf(pfl)),
         "Lập tích các thừa số chung và riêng với số mũ lớn nhất ta được $\\text{BCNN}(%s, %s) = %s$." % (a, b, fmt_pf(pfl))),
        ("Giá trị của $\\text{BCNN}(%s, %s)$ bằng $%s$" % (a, b, L // 2),
         "Sai vì $\\text{BCNN}(%s, %s) = %s = %s$." % (a, b, fmt_pf(pfl), L))
    ]
    list_vdc = [
        ("\\True Bội chung nhỏ nhất khác $0$ là $%s$, do đó số bội chung nhỏ hơn $%s$ của hai số là $3$ số" % (L, 2 * L + 5),
         "Các bội chung nhỏ hơn $%s$ là $0; %s; %s$, gồm đúng $3$ số." % (2 * L + 5, L, 2 * L)),
        ("Tích $\\text{BCNN}(%s, %s) \\cdot \\text{ƯCLN}(%s, %s)$ nhỏ hơn $%s \\cdot %s$" % (a, b, a, b, a, b),
         "Sai vì $\\text{ƯCLN}(a, b) \\cdot \\text{BCNN}(a, b) = a \\cdot b = %s$." % (a * b))
    ]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
