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

def get_divs(n):
    return [i for i in range(1, n + 1) if n % i == 0]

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

def bt_dang6_p2_b4_c2_ds6(self):
    n = random.randint(10, 35)
    c1, c2 = random.choice([(8, 15), (9, 14), (10, 21), (14, 15), (9, 16)])
    b1, b2 = random.choice([(12, 18), (15, 25), (14, 21), (18, 27)])
    odd1 = 2 * random.randint(6, 18) + 1
    odd2 = odd1 + 2
    noidungcauhoi = "Xét khái niệm hai số nguyên tố cùng nhau trên các cặp số tự nhiên sau: $(%s; %s)$, $(%s; %s)$, $(%s; %s)$ và $(%s; %s)$." % (n, n + 1, c1, c2, b1, b2, odd1, odd2)
    list_nb = [
        ("\\True Hai số tự nhiên liên tiếp $%s$ và $%s$ luôn nguyên tố cùng nhau" % (n, n + 1),
         "Gọi $d = \\text{ƯCLN}(%s, %s)$. Khi đó $(%s - %s) \\vdots d$ hay $1 \\vdots d$, suy ra $d = 1$.\\\\Vậy $%s$ và $%s$ nguyên tố cùng nhau." % (n, n + 1, n + 1, n, n, n + 1)),
        ("Hai số $%s$ và $%s$ có ước chung lớn nhất bằng $2$" % (n, n + 1),
         "Sai vì hai số tự nhiên liên tiếp luôn có $\\text{ƯCLN}(%s, %s) = 1$." % (n, n + 1))
    ]
    list_th = [
        ("\\True Hai số $%s$ và $%s$ đều là hợp số nhưng vẫn nguyên tố cùng nhau" % (c1, c2),
         "Cả $%s$ và $%s$ đều là hợp số và $\\text{ƯCLN}(%s, %s) = 1$ nên chúng là hai số nguyên tố cùng nhau." % (c1, c2, c1, c2)),
        ("Muốn hai số nguyên tố cùng nhau thì ít nhất một trong hai số phải là số nguyên tố" % (),
         "Sai vì có nhiều cặp đều là hợp số nhưng vẫn nguyên tố cùng nhau, ví dụ $%s$ và $%s$." % (c1, c2))
    ]
    gb = math.gcd(b1, b2)
    list_vd = [
        ("\\True Cặp số $(%s; %s)$ không nguyên tố cùng nhau vì $\\text{ƯCLN}(%s, %s) = %s > 1$" % (b1, b2, b1, b2, gb),
         "Ta có $%s \\vdots %s$ và $%s \\vdots %s$ với $\\text{ƯCLN}(%s, %s) = %s > 1$, nên $(%s; %s)$ không nguyên tố cùng nhau." % (b1, gb, b2, gb, b1, b2, gb, b1, b2)),
        ("Hai số $%s$ và $%s$ nguyên tố cùng nhau vì cùng là hợp số" % (b1, b2),
         "Sai vì $\\text{ƯCLN}(%s, %s) = %s \\neq 1$." % (b1, b2, gb))
    ]
    list_vdc = [
        ("\\True Hai số lẻ liên tiếp $%s$ và $%s$ là hai số nguyên tố cùng nhau" % (odd1, odd2),
         "Gọi $d = \\text{ƯCLN}(%s, %s)$. Suy ra $(%s - %s) \\vdots d$ hay $2 \\vdots d$, nhưng $%s$ là số lẻ nên $d$ lẻ, suy ra $d = 1$." % (odd1, odd2, odd2, odd1, odd1)),
        ("Hai số lẻ liên tiếp $%s$ và $%s$ có ước chung lớn nhất bằng $2$" % (odd1, odd2),
         "Sai vì $%s$ và $%s$ đều lẻ nên không chia hết cho $2$, do đó $\\text{ƯCLN}(%s, %s) = 1$." % (odd1, odd2, odd1, odd2))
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
