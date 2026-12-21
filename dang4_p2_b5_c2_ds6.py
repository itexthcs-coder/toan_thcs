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

def bt_dang4_p2_b5_c2_ds6(self):
    p, q, r, s = sorted(random.sample([2, 3, 5, 7, 11], 4))
    e1, e2, e3 = random.sample([1, 2, 3], 3)
    f1, f2 = random.sample([1, 2, 3], 2)
    da_d = {p: e1, q: f1}
    db_d = {p: e2, q: f2, r: 1}
    dc_d = {p: e3, s: 1}
    l_dict = {p: max(e1, e2, e3), q: max(f1, f2), r: 1, s: 1}
    g_dict = {p: min(e1, e2, e3)}
    l_ab = {p: max(e1, e2), q: max(f1, f2), r: 1}
    noidungcauhoi = "Cho ba số tự nhiên viết dưới dạng phân tích nguyên tố: $a = %s$, $b = %s$ và $c = %s$." % (fmt_pf(da_d), fmt_pf(db_d), fmt_pf(dc_d))
    list_nb = [
        ("\\True Tất cả các thừa số nguyên tố chung và riêng của $a, b, c$ là $%s, %s, %s$ và $%s$" % (p, q, r, s),
         "Gom tất cả các thừa số nguyên tố xuất hiện trong ít nhất một số ta được $%s, %s, %s, %s$." % (p, q, r, s)),
        ("Vì $%s$ chỉ xuất hiện ở $c$ nên không có mặt trong $\\text{BCNN}(a, b, c)$" % s,
         "Sai vì khi tìm $\\text{BCNN}$ ta chọn cả thừa số chung và riêng, nên $%s$ vẫn có mặt." % s)
    ]
    list_th = [
        ("\\True Giá trị $\\text{ƯCLN}(a, b, c) = %s$" % fmt_pf(g_dict),
         "Thừa số nguyên tố chung duy nhất của cả ba số là $%s$ với số mũ nhỏ nhất là $%s$, nên $\\text{ƯCLN}(a, b, c) = %s$." % (p, min(e1, e2, e3), fmt_pf(g_dict))),
        ("Giá trị $\\text{BCNN}(a, b) = %s$" % fmt_pf({p: max(e1, e2), q: max(f1, f2)}),
         "Sai vì trong $b$ còn có thừa số riêng $%s$, nên $\\text{BCNN}(a, b) = %s$." % (r, fmt_pf(l_ab)))
    ]
    list_vd = [
        ("\\True Giá trị của $\\text{BCNN}(a, b, c)$ là $%s$" % fmt_pf(l_dict),
         "Chọn các thừa số chung và riêng với số mũ lớn nhất ta được $\\text{BCNN}(a, b, c) = %s$." % fmt_pf(l_dict)),
        ("Trong $\\text{BCNN}(a, b, c)$, số mũ của thừa số $%s$ bằng $%s$" % (p, min(e1, e2, e3)),
         "Sai vì số mũ lớn nhất của $%s$ là $%s$." % (p, max(e1, e2, e3)))
    ]
    list_vdc = [
        ("\\True Thương $\\dfrac{\\text{BCNN}(a, b, c)}{\\text{ƯCLN}(a, b, c)}$ chia hết cho cả $%s$ và $%s$" % (q, s),
         "Thương này chứa các thừa số $%s^{%s} \\cdot %s \\cdot %s$ nên chia hết cho cả $%s$ và $%s$." % (q, max(f1, f2), r, s, q, s)),
        ("Vì $a, b, c$ có chứa thừa số $%s$ với số mũ khác nhau nên $\\text{BCNN}(a, b, c)$ không chia hết cho $c$" % p,
         "Sai vì bội chung của $a, b, c$ luôn chia hết cho tất cả các số $a, b, c$." % ())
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
