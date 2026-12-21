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

def bt_dang17_p2_b4_c2_ds6(self):
    g = random.choice([6, 8, 9, 10, 12, 15])
    k1, k2, k3 = random.choice([(3, 4, 5), (2, 3, 5), (3, 5, 7), (4, 5, 7)])
    a, b, c = g * k1, g * k2, g * k3
    divs = get_divs(g)
    gt1_divs = [x for x in divs if x > 1]
    noidungcauhoi = "Một lớp học chuẩn bị $%s$ quyển vở, $%s$ chiếc bút bi và $%s$ chiếc thước kẻ để chia đều vào các phần thưởng sao cho số vở, số bút và số thước trong mỗi phần thưởng là như nhau (chia hết không dư)." % (a, b, c)
    list_nb = [
        ("\\True Số phần thưởng chia được phải là ước chung của $%s, %s$ và $%s$" % (a, b, c),
         "Để chia đều cả ba loại đồ dùng mà không dư thì số phần thưởng là ước của cả $%s, %s$ và $%s$." % (a, b, c)),
        ("Có thể chia thành $%s$ phần thưởng đều nhau" % (g + 2),
         "Sai vì $%s$ không chia hết cho $%s$." % (a, g + 2))
    ]
    list_th = [
        ("\\True Số phần thưởng nhiều nhất có thể chia được là $%s$ phần thưởng" % g,
         "Số phần thưởng nhiều nhất là $\\text{ƯCLN}(%s, %s, %s) = %s$." % (a, b, c, g)),
        ("Số phần thưởng nhiều nhất có thể chia được là $\\text{ƯCLN}(%s, %s) = %s$" % (a, b, g * math.gcd(k1, k2) if math.gcd(k1, k2) > 1 else 2 * g),
         "Sai vì phải chia đều cả thước kẻ nên số phần thưởng nhiều nhất là $\\text{ƯCLN}(%s, %s, %s) = %s$." % (a, b, c, g))
    ]
    list_vd = [
        ("\\True Nếu chia thành nhiều phần thưởng nhất thì mỗi phần thưởng có đúng $%s$ đồ dùng các loại" % (k1 + k2 + k3),
         "Khi chia thành $%s$ phần thưởng, mỗi phần có $%s$ quyển vở, $%s$ bút bi và $%s$ thước kẻ, tổng cộng là $%s + %s + %s = %s$ đồ dùng." % (g, k1, k2, k3, k1, k2, k3, k1 + k2 + k3)),
        ("Khi chia thành nhiều phần thưởng nhất thì mỗi phần có $%s$ quyển vở và $%s$ chiếc bút bi" % (k2, k1),
         "Sai vì số vở mỗi phần là $%s : %s = %s$ quyển và số bút mỗi phần là $%s : %s = %s$ chiếc." % (a, g, k1, b, g, k2))
    ]
    list_vdc = [
        ("\\True Nếu yêu cầu phải chia thành nhiều hơn $1$ phần thưởng thì có đúng $%s$ cách chia" % len(gt1_divs),
         "Các ước của $%s$ lớn hơn $1$ là $\\{%s\\}$, nên có đúng $%s$ cách chia." % (g, "; ".join(str(x) for x in gt1_divs), len(gt1_divs))),
        ("Nếu chỉ chia thành $%s$ phần thưởng thì mỗi phần thưởng có $%s$ quyển vở" % (divs[1], k1),
         "Sai vì khi chia thành $%s$ phần thưởng thì mỗi phần có $%s : %s = %s$ quyển vở." % (divs[1], a, divs[1], a // divs[1]))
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
