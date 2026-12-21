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

def bt_dang16_p2_b4_c2_ds6(self):
    d = random.choice([6, 8, 9, 12, 15])
    k1, k2 = random.sample([3, 4, 5, 7], 2)
    while math.gcd(k1, k2) != 1:
        k1, k2 = random.sample([3, 4, 5, 7], 2)
    if k1 > k2:
        k1, k2 = k2, k1
    a, b = d * k1, d * k2
    divs = get_divs(d)
    total_bars = k1 + k2
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,1.2) rectangle (4,1.7);\n"
        "\\draw[line width=1pt] (0,0) rectangle (6,0.5);\n"
        "\\draw[<->, line width=1pt] (0,1.9)--(4,1.9) node[midway, above] {$%s\\text{ dm}$};\n"
        "\\draw[<->, line width=1pt] (0,0.7)--(6,0.7) node[midway, above] {$%s\\text{ dm}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (a, b)
    noidungcauhoi = "Một bác thợ mộc muốn làm kệ để đồ từ hai tấm gỗ dài $%s\\text{ dm}$ và $%s\\text{ dm}$. Bác muốn cắt hai tấm gỗ này thành các thanh gỗ có cùng độ dài $x\\text{ dm}$ ($x \\in \\mathbb{N}^*$) mà không để thừa mẩu gỗ nào.\n" % (a, b) + tikz
    list_nb = [
        ("\\True Để không thừa mẩu gỗ nào, $x$ phải là ước chung của $%s$ và $%s$" % (a, b),
         "Vì hai tấm gỗ dài $%s\\text{ dm}$ và $%s\\text{ dm}$ đều cắt hết thành các đoạn $x\\text{ dm}$ nên $%s \\vdots x$ và $%s \\vdots x$, suy ra $x \\in \\text{ƯC}(%s, %s)$." % (a, b, a, b, a, b)),
        ("Độ dài mỗi thanh gỗ được cắt có thể là $x = %s\\text{ dm}$" % (d + 1),
         "Sai vì $%s$ không chia hết cho $%s$." % (a, d + 1))
    ]
    list_th = [
        ("\\True Độ dài lớn nhất có thể của mỗi thanh gỗ được cắt là $%s\\text{ dm}$" % d,
         "Độ dài lớn nhất là $\\text{ƯCLN}(%s, %s) = %s\\text{ dm}$." % (a, b, d)),
        ("Có thể cắt được mỗi thanh gỗ dài $%s\\text{ dm}$ để được ít thanh nhất" % (2 * d),
         "Sai vì $2 \\cdot %s = %s > \\text{ƯCLN}(%s, %s) = %s$, không chia hết được cả hai tấm gỗ." % (d, 2 * d, a, b, d))
    ]
    list_vd = [
        ("\\True Có tất cả $%s$ cách chọn độ dài $x$ (đơn vị $\\text{dm}$) để cắt hết hai tấm gỗ" % len(divs),
         "Vì $\\text{ƯCLN}(%s, %s) = %s$ nên $\\text{ƯC}(%s, %s) = \\{%s\\}$, có tất cả $%s$ cách chọn độ dài $x$." % (a, b, d, a, b, "; ".join(str(v) for v in divs), len(divs))),
        ("Nếu cắt thành các thanh gỗ dài $%s\\text{ dm}$ thì mỗi tấm gỗ cắt được đều là $%s$ thanh" % (d, k1),
         "Sai vì tấm dài $%s\\text{ dm}$ cắt được $%s : %s = %s$ thanh, còn tấm dài $%s\\text{ dm}$ cắt được $%s : %s = %s$ thanh." % (a, a, d, k1, b, b, d, k2))
    ]
    list_vdc = [
        ("\\True Khi cắt mỗi thanh gỗ dài $%s\\text{ dm}$, tổng số thanh gỗ bác thợ mộc thu được là $%s$ thanh" % (d, total_bars),
         "Số thanh cắt được từ hai tấm gỗ lần lượt là $%s : %s = %s$ thanh và $%s : %s = %s$ thanh.\\\\Tổng cộng có $%s + %s = %s$ thanh gỗ." % (a, d, k1, b, d, k2, k1, k2, total_bars)),
        ("Nếu cắt mỗi thanh gỗ dài $%s\\text{ dm}$ thì bác thợ mộc thu được ít hơn $%s$ thanh gỗ" % (d // 2 if d % 2 == 0 else d // 3, total_bars),
         "Sai vì cắt thanh ngắn hơn thì tổng số thanh gỗ thu được phải nhiều hơn $%s$ thanh." % total_bars)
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
