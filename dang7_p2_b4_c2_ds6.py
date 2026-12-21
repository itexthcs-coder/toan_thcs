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

def bt_dang7_p2_b4_c2_ds6(self):
    p, q = random.choice([(3, 5), (2, 7), (4, 9), (5, 8), (3, 7)])
    k = random.choice([6, 8, 9, 12, 15])
    a1, b1 = p * k, q * k
    a2, b2 = random.choice([(13, 36), (17, 45), (23, 81), (19, 42), (11, 24)])
    k3 = random.choice([4, 5, 7])
    p3, q3 = random.choice([(5, 6), (7, 9), (8, 11), (4, 7)])
    a3, b3 = p3 * k3, q3 * k3
    noidungcauhoi = "Cho ba phân số sau: $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$." % (a1, b1, a2, b2, a3, b3)
    list_nb = [
        ("\\True Phân số $\\dfrac{%s}{%s}$ đã là phân số tối giản" % (a2, b2),
         "Ta có $\\text{ƯCLN}(%s, %s) = 1$ nên phân số $\\dfrac{%s}{%s}$ là phân số tối giản." % (a2, b2, a2, b2)),
        ("Phân số $\\dfrac{%s}{%s}$ đã là phân số tối giản" % (a1, b1),
         "Sai vì $\\text{ƯCLN}(%s, %s) = %s > 1$ nên phân số $\\dfrac{%s}{%s}$ chưa tối giản." % (a1, b1, k, a1, b1))
    ]
    list_th = [
        ("\\True Để rút gọn $\\dfrac{%s}{%s}$ một bước về phân số tối giản, ta chia cả tử và mẫu cho $%s$" % (a1, b1, k),
         "Vì $\\text{ƯCLN}(%s, %s) = %s$ nên chia cả tử và mẫu cho $%s$ ta thu được phân số tối giản ngay." % (a1, b1, k, k)),
        ("Để rút gọn $\\dfrac{%s}{%s}$ về phân số tối giản, ta chỉ cần chia cả tử và mẫu cho $%s$" % (a1, b1, 2 if k % 2 == 0 else 3),
         "Sai vì nếu chỉ chia cho $%s$ thì tử và mẫu mới vẫn còn ước chung lớn hơn $1$." % (2 if k % 2 == 0 else 3))
    ]
    list_vd = [
        ("\\True Phân số tối giản của $\\dfrac{%s}{%s}$ là $\\dfrac{%s}{%s}$" % (a1, b1, p, q),
         "Ta có $\\dfrac{%s}{%s} = \\dfrac{%s : %s}{%s : %s} = \\dfrac{%s}{%s}$ với $\\text{ƯCLN}(%s, %s) = 1$." % (a1, b1, a1, k, b1, k, p, q, p, q)),
        ("Khi rút gọn $\\dfrac{%s}{%s}$ về phân số tối giản, ta được $\\dfrac{%s}{%s}$" % (a3, b3, q3, p3),
         "Sai vì $\\dfrac{%s}{%s} = \\dfrac{%s : %s}{%s : %s} = \\dfrac{%s}{%s}$." % (a3, b3, a3, k3, b3, k3, p3, q3))
    ]
    list_vdc = [
        ("\\True Trong ba phân số đã cho, có đúng $2$ phân số chưa tối giản và tổng hai mẫu sau khi rút gọn tối giản cùng $\\dfrac{%s}{%s}$ là $%s$" % (a2, b2, q + b2 + q3),
         "Hai phân số chưa tối giản rút gọn được $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$.\\\\Tổng ba mẫu số tối giản là $%s + %s + %s = %s$." % (p, q, p3, q3, q, b2, q3, q + b2 + q3)),
        ("Cả ba phân số đã cho đều có thể rút gọn để tử và mẫu nhỏ hơn ban đầu" % (),
         "Sai vì phân số $\\dfrac{%s}{%s}$ đã tối giản nên không thể rút gọn thêm nữa." % (a2, b2))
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
