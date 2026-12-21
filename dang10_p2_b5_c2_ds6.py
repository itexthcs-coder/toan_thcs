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

def bt_dang10_p2_b5_c2_ds6(self):
    a, b, c = random.choice([(4, 5, 6), (6, 8, 12), (4, 6, 9), (8, 10, 12), (6, 9, 12)])
    L = lcm3(a, b, c)
    k = random.choice([1, 2, 3])
    low = L
    high = 3 * L
    sols = [L - k, 2 * L - k]
    noidungcauhoi = "Tìm các số tự nhiên $x$ thỏa mãn $%s < x < %s$ sao cho khi chia $x$ cho $%s, %s, %s$ lần lượt được các số dư là $%s, %s$ và $%s$." % (low, high, a, b, c, a - k, b - k, c - k)
    list_nb = [
        ("\\True Vì các số dư đều kém số chia đúng $%s$ đơn vị nên $(x + %s) \\in \\text{BC}(%s, %s, %s)$" % (k, k, a, b, c),
         "Khi cộng thêm $%s$ vào $x$, ta được $x + %s$ chia hết cho cả $%s, %s, %s$, tức là $(x + %s) \\in \\text{BC}(%s, %s, %s)$." % (k, k, a, b, c, k, a, b, c)),
        ("Ta có $(x - %s)$ chia hết cho cả $%s, %s$ và $%s$" % (k, a, b, c),
         "Sai vì $x$ chia $%s$ dư $%s = %s - %s$ nên phải cộng thêm $%s$ mới chia hết." % (a, a - k, a, k, k))
    ]
    list_th = [
        ("\\True Giá trị của $\\text{BCNN}(%s, %s, %s)$ bằng $%s$" % (a, b, c, L),
         "Phân tích các số $%s, %s, %s$ ra thừa số nguyên tố tìm được $\\text{BCNN}(%s, %s, %s) = %s$." % (a, b, c, a, b, c, L)),
        ("Nếu chỉ tìm số tự nhiên $x$ nhỏ nhất khác $0$ (không xét giới hạn trên) thì $x = %s$" % (L + k),
         "Sai vì $x + %s = %s \\Rightarrow x = %s - %s = %s$." % (k, L, L, k, L - k))
    ]
    list_vd = [
        ("\\True Không có giá trị $x$ nào trong khoảng $(%s; %s)$? Không, thực tế có đúng $1$ giá trị là $x = %s$" % (low, high, sols[1]),
         "Vì $%s < x < %s$ nên $%s < x + %s < %s$. Bội của $%s$ trong khoảng này chỉ có $x + %s = %s$, suy ra $x = %s$." % (low, high, low + k, k, high + k, L, k, 2 * L, sols[1])),
        ("Các giá trị $x$ tìm được đều là bội của $%s$" % L,
         "Sai vì $x + %s$ mới là bội của $%s$, còn bản thân $x$ chia $%s$ dư $%s$." % (k, L, L, L - k))
    ]
    list_vd[0] = (
        "\\True Trong khoảng từ $%s$ đến $%s$, chỉ có đúng $1$ số $x$ thỏa mãn là $x = %s$" % (low, high, sols[1]),
        "Từ $%s < x < %s \\Rightarrow %s < x + %s < %s$. Bội của $%s$ duy nhất trong khoảng này là $%s$, nên $x = %s - %s = %s$." % (low, high, low + k, k, high + k, L, 2 * L, 2 * L, k, sols[1])
    )
    list_vdc = [
        ("\\True Kiểm tra lại với $x = %s$, khi chia cho $%s$ ta được số dư là $%s$" % (sols[1], a, a - k),
         "Ta có $%s = %s \\cdot %s + %s$ nên số dư khi chia cho $%s$ đúng bằng $%s$." % (sols[1], a, sols[1] // a, sols[1] % a, a, a - k)),
        ("Giá trị $x = %s$ cũng nằm trong khoảng từ $%s$ đến $%s$ và thỏa mãn bài toán" % (sols[0], low, high),
         "Sai vì $%s < %s$, không lớn hơn $%s$." % (sols[0], low, low))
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
