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

def bt_dang6_p2_b5_c2_ds6(self):
    q1, q2, q3 = random.choice([(6, 8, 9), (4, 6, 9), (6, 9, 12), (8, 10, 12), (4, 9, 12)])
    p1 = 1
    p2 = 5 if math.gcd(5, q2) == 1 else 7
    p3 = 7 if math.gcd(7, q3) == 1 else 5
    L = lcm3(q1, q2, q3)
    f1, f2, f3 = L // q1, L // q2, L // q3
    t1, t2, t3 = p1 * f1, p2 * f2, p3 * f3
    noidungcauhoi = "Quy đồng mẫu ba phân số $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ bằng cách chọn mẫu chung nhỏ nhất." % (p1, q1, p2, q2, p3, q3)
    list_nb = [
        ("\\True Mẫu số chung nhỏ nhất của ba phân số là $%s$" % L,
         "Ta có $\\text{BCNN}(%s, %s, %s) = %s$ nên mẫu chung nhỏ nhất là $%s$." % (q1, q2, q3, L, L)),
        ("Mẫu số chung nhỏ nhất của ba phân số là $%s$" % (q1 * q2 * q3),
         "Sai vì $%s$ là tích ba mẫu nhưng chưa nhỏ nhất; $\\text{BCNN}(%s, %s, %s) = %s$." % (q1 * q2 * q3, q1, q2, q3, L))
    ]
    list_th = [
        ("\\True Thừa số phụ tương ứng của ba phân số lần lượt là $%s$, $%s$ và $%s$" % (f1, f2, f3),
         "Chia mẫu chung $%s$ lần lượt cho $%s, %s, %s$ được thừa số phụ là $%s, %s, %s$." % (L, q1, q2, q3, f1, f2, f3)),
        ("Thừa số phụ của phân số $\\dfrac{%s}{%s}$ bằng $%s$" % (p2, q2, f1),
         "Sai vì thừa số phụ của $\\dfrac{%s}{%s}$ là $%s : %s = %s$." % (p2, q2, L, q2, f2))
    ]
    list_vd = [
        ("\\True Sau khi quy đồng, phân số $\\dfrac{%s}{%s}$ trở thành $\\dfrac{%s}{%s}$" % (p2, q2, t2, L),
         "Nhân cả tử và mẫu của $\\dfrac{%s}{%s}$ với $%s$ ta được $\\dfrac{%s}{%s}$." % (p2, q2, f2, t2, L)),
        ("Sau khi quy đồng, phân số $\\dfrac{%s}{%s}$ trở thành $\\dfrac{%s}{%s}$" % (p3, q3, p3, L),
         "Sai vì phải nhân cả tử và mẫu với $%s$ để được $\\dfrac{%s}{%s}$." % (f3, t3, L))
    ]
    list_vdc = [
        ("\\True Tổng ba tử số của các phân số sau khi quy đồng bằng $%s$" % (t1 + t2 + t3),
         "Ba phân số sau quy đồng là $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$.\\\\Tổng ba tử số là $%s + %s + %s = %s$." % (t1, L, t2, L, t3, L, t1, t2, t3, t1 + t2 + t3)),
        ("Ba phân số sau khi quy đồng đều có mẫu chung là $%s$ và tử số lớn nhất là $%s$" % (L, t1),
         "Sai vì ba tử số sau quy đồng là $%s, %s, %s$, lớn nhất là $%s$." % (t1, t2, t3, max(t1, t2, t3)))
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
