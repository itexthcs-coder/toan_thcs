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

def bt_dang5_p2_b5_c2_ds6(self):
    triples = [(12, 15, 20), (15, 20, 30), (18, 24, 36), (12, 18, 24), (10, 15, 25)]
    a, b, c = random.choice(triples)
    L = lcm3(a, b, c)
    M = L * 4 + 10
    bcs = [L * i for i in range(5)]
    in_r = [x for x in bcs if 100 <= x <= M]
    noidungcauhoi = "Cho ba số tự nhiên $%s, %s$ và $%s$." % (a, b, c)
    list_nb = [
        ("\\True Giá trị $\\text{BCNN}(%s, %s, %s) = %s$" % (a, b, c, L),
         "Phân tích ra thừa số nguyên tố tìm được $\\text{BCNN}(%s, %s, %s) = %s$." % (a, b, c, L)),
        ("Số $%s$ không phải là bội chung của $%s, %s, %s$" % (2 * L, a, b, c),
         "Sai vì $%s = 2 \\cdot %s$ chia hết cho cả $%s, %s, %s$ nên $%s \\in \\text{BC}(%s, %s, %s)$." % (2 * L, L, a, b, c, 2 * L, a, b, c))
    ]
    list_th = [
        ("\\True Các bội chung nhỏ hơn $%s$ của $%s, %s, %s$ là $\\{%s\\}$" % (M, a, b, c, "; ".join(str(x) for x in bcs)),
         "Các bội của $%s$ nhỏ hơn $%s$ là $0; %s; %s; %s; %s$." % (L, M, L, 2 * L, 3 * L, 4 * L)),
        ("Có tất cả $4$ bội chung khác $0$ và nhỏ hơn $%s$ của ba số đã cho" % (3 * L),
         "Sai vì các bội chung khác $0$ và nhỏ hơn $%s$ chỉ có $%s$ và $%s$ (gồm $2$ số)." % (3 * L, L, 2 * L))
    ]
    list_vd = [
        ("\\True Có đúng $%s$ bội chung của $%s, %s, %s$ nằm trong đoạn từ $100$ đến $%s$" % (len(in_r), a, b, c, M),
         "Trong các bội của $%s$, các số nằm từ $100$ đến $%s$ là $\\{%s\\}$, gồm $%s$ số." % (L, M, "; ".join(str(x) for x in in_r), len(in_r))),
        ("Tổng tất cả các bội chung khác $0$ và nhỏ hơn $%s$ của ba số bằng $%s$" % (3 * L + 5, 5 * L),
         "Sai vì các bội chung khác $0$ nhỏ hơn $%s$ là $%s; %s; %s$, có tổng là $%s$." % (3 * L + 5, L, 2 * L, 3 * L, 6 * L))
    ]
    list_vdc = [
        ("\\True Bội chung lớn nhất có ba chữ số của $%s, %s, %s$ là $%s$" % (a, b, c, (999 // L) * L),
         "Ta có $999 : %s$ được thương nguyên là $%s$, nên bội chung có $3$ chữ số lớn nhất là $%s \\cdot %s = %s$." % (L, 999 // L, L, 999 // L, (999 // L) * L)),
        ("Số nhỏ nhất có bốn chữ số thuộc $\\text{BC}(%s, %s, %s)$ là $%s$" % (a, b, c, ((999 // L) + 2) * L),
         "Sai vì số có bốn chữ số nhỏ nhất chia hết cho $%s$ là $%s \\cdot %s = %s$." % (L, (999 // L) + 1, L, ((999 // L) + 1) * L))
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
