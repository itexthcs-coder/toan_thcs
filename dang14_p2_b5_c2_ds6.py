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

def bt_dang14_p2_b5_c2_ds6(self):
    d = random.choice([4, 5, 6, 8, 10])
    M = random.choice([6, 10, 12, 15])
    L = d * M
    pairs = [(x, M // x) for x in range(1, int(M ** 0.5) + 1) if M % x == 0 and math.gcd(x, M // x) == 1]
    ab_pairs = [(d * x, d * y) for (x, y) in pairs]
    max_sum_pair = ab_pairs[0]
    min_sum_pair = ab_pairs[-1]
    noidungcauhoi = "Tìm các cặp số tự nhiên $(a; b)$ với $a \\le b$ thỏa mãn $\\text{ƯCLN}(a, b) = %s$ và $\\text{BCNN}(a, b) = %s$." % (d, L)
    list_nb = [
        ("\\True Tích $a \\cdot b$ luôn bằng $%s$" % (d * L),
         "Theo hệ thức, $a \\cdot b = \\text{ƯCLN}(a, b) \\cdot \\text{BCNN}(a, b) = %s \\cdot %s = %s$." % (d, L, d * L)),
        ("Khi đặt $a = %s x, b = %s y$ với $\\text{ƯCLN}(x, y) = 1$ thì $x \\cdot y = %s$" % (d, d, L),
         "Sai vì $%s x y = %s \\Rightarrow x \\cdot y = %s : %s = %s$." % (d, L, L, d, M))
    ]
    list_th = [
        ("\\True Có đúng $%s$ cặp số tự nhiên $(a; b)$ với $a \\le b$ thỏa mãn đề bài" % len(ab_pairs),
         "Các cặp $(x; y)$ thỏa mãn $x \\le y, x \\cdot y = %s, \\text{ƯCLN}(x, y) = 1$ là %s, ứng với $%s$ cặp $(a; b)$." % (M, ", ".join("(%s; %s)" % p for p in pairs), len(ab_pairs))),
        ("Cặp số $(%s; %s)$ là một nghiệm với $a \\le b$ và có tổng nhỏ nhất" % (d, L),
         "Sai vì cặp $(%s; %s)$ có tổng $%s$ lớn nhất; cặp có tổng nhỏ nhất là $(%s; %s)$ với tổng $%s$." % (d, L, d + L, min_sum_pair[0], min_sum_pair[1], min_sum_pair[0] + min_sum_pair[1]))
    ]
    list_vd = [
        ("\\True Giá trị nhỏ nhất của tổng $a + b$ bằng $%s$" % (min_sum_pair[0] + min_sum_pair[1]),
         "Trong các cặp %s, tổng nhỏ nhất là $%s + %s = %s$." % (", ".join("(%s; %s)" % p for p in ab_pairs), min_sum_pair[0], min_sum_pair[1], min_sum_pair[0] + min_sum_pair[1])),
        ("Trong mọi nghiệm tìm được, hiệu $b - a$ đều bằng $%s$" % (L - d),
         "Sai vì với cặp $(%s; %s)$ thì $b - a = %s \\neq %s$." % (min_sum_pair[0], min_sum_pair[1], min_sum_pair[1] - min_sum_pair[0], L - d))
    ]
    list_vdc = [
        ("\\True Với cặp có $a < b$ lớn nhất là $(%s; %s)$ thì $a = %s$ và $b = %s$" % (max_sum_pair[0], max_sum_pair[1], max_sum_pair[0], max_sum_pair[1]),
         "Khi $x = 1, y = %s$ ta được cặp $(%s; %s)$ thỏa mãn $\\text{ƯCLN} = %s$ và $\\text{BCNN} = %s$." % (M, max_sum_pair[0], max_sum_pair[1], d, L)),
        ("Tổng tất cả các giá trị $a$ có thể có là $%s$" % (sum(p[0] for p in ab_pairs) + d),
         "Sai vì tổng các giá trị $a$ là $%s$." % sum(p[0] for p in ab_pairs))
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
