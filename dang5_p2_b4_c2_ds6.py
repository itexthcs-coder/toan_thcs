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

def bt_dang5_p2_b4_c2_ds6(self):
    d = random.choice([12, 15, 18, 20, 24, 28, 30])
    triples = [(2, 3, 5), (2, 4, 7), (3, 4, 5), (2, 5, 7)]
    k1, k2, k3 = random.choice(triples)
    a, b, c = d * k1, d * k2, d * k3
    divs = get_divs(d)
    odd_divs = [x for x in divs if x % 2 == 1]
    gt4_divs = [x for x in divs if x > 4]
    noidungcauhoi = "Cho ba số tự nhiên $%s, %s$ và $%s$." % (a, b, c)
    list_nb = [
        ("\\True Giá trị $\\text{ƯCLN}(%s, %s, %s) = %s$" % (a, b, c, d),
         "Phân tích ra thừa số nguyên tố: $%s = %s$, $%s = %s$, $%s = %s$.\\\\Từ đó suy ra $\\text{ƯCLN}(%s, %s, %s) = %s$." % (a, fmt_pf(prime_factors_dict(a)), b, fmt_pf(prime_factors_dict(b)), c, fmt_pf(prime_factors_dict(c)), a, b, c, d)),
        ("Giá trị $\\text{ƯCLN}(%s, %s, %s)$ bằng $%s$" % (a, b, c, 2 * d),
         "Sai vì $%s$ không chia hết cho $%s$, và $\\text{ƯCLN}(%s, %s, %s) = %s$." % (a, 2 * d, a, b, c, d))
    ]
    list_th = [
        ("\\True Tập hợp $\\text{ƯC}(%s, %s, %s)$ là $\\{%s\\}$" % (a, b, c, "; ".join(str(x) for x in divs)),
         "Các ước chung của $%s, %s, %s$ là tất cả các ước của $%s$, tức là $\\{%s\\}$." % (a, b, c, d, "; ".join(str(x) for x in divs))),
        ("Số $%s$ không thuộc tập hợp $\\text{ƯC}(%s, %s, %s)$" % (divs[1], a, b, c),
         "Sai vì $%s$ là ước của $%s$ nên $%s \\in \\text{ƯC}(%s, %s, %s)$." % (divs[1], d, divs[1], a, b, c))
    ]
    list_vd = [
        ("\\True Trong $\\text{ƯC}(%s, %s, %s)$ có đúng $%s$ ước chung là số lẻ" % (a, b, c, len(odd_divs)),
         "Các phần tử lẻ trong $\\text{ƯC}(%s, %s, %s)$ là $\\{%s\\}$, gồm $%s$ số." % (a, b, c, "; ".join(str(x) for x in odd_divs), len(odd_divs))),
        ("Tổng của tất cả các ước chung lớn hơn $4$ bằng $%s$" % (sum(gt4_divs) + 3),
         "Sai vì các ước chung lớn hơn $4$ là $\\{%s\\}$, có tổng là $%s$." % ("; ".join(str(x) for x in gt4_divs), sum(gt4_divs)))
    ]
    list_vdc = [
        ("\\True Các ước chung lớn hơn $4$ của ba số đã cho là $\\{%s\\}$" % ("; ".join(str(x) for x in gt4_divs)),
         "Từ $\\text{ƯC}(%s, %s, %s) = \\{%s\\}$, chọn các số lớn hơn $4$ ta được $\\{%s\\}$." % (a, b, c, "; ".join(str(x) for x in divs), "; ".join(str(x) for x in gt4_divs))),
        ("Có tất cả $%s$ số tự nhiên lớn hơn $4$ thuộc $\\text{ƯC}(%s, %s, %s)$" % (len(gt4_divs) + 2, a, b, c),
         "Sai vì chỉ có đúng $%s$ ước chung lớn hơn $4$ là %s." % (len(gt4_divs), ", ".join("$" + str(x) + "$" for x in gt4_divs)))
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
