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

def fmt_int_space(n):
    sign = "-" if n < 0 else ""
    s = str(abs(n))
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return sign + '\\,'.join(reversed(res))

def bt_dang6_p2_b2_c3_ds6(self):
    if random.choice([True, False]):
        a = random.choice([-5, -4, -3, -2])
        c = random.choice([2, 3, 4, 5])
    else:
        a = random.choice([2, 3, 4, 5])
        c = random.choice([-5, -4, -3, -2])
    b = c - a
    abs_a, abs_b, abs_c = abs(a), abs(b), abs(c)
    xmin = min(a, c) - 1
    xmax = max(a, c) + 1
    ticks_str = ','.join(str(t) for t in range(xmin, xmax + 1))

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[->, line width=1pt] (%s,0)--(%s,0);\n"
        "\\foreach \\x in {%s} {\\draw[line width=1pt] (\\x,0.12)--(\\x,-0.12);}\n"
        "\\fill (0,0) circle (1.8pt) node[below=4pt] {$0$} node[above=4pt] {$O$};\n"
        "\\fill (1,0) circle (1.5pt) node[below=4pt] {$1$};\n"
        "\\fill (%s,0) circle (1.5pt) node[below=4pt] {$%s$};\n"
        "\\fill (%s,0) circle (1.5pt) node[below=4pt] {$%s$};\n"
        "\\draw[->, line width=1pt] (0,0.45)--(%s,0.45);\n"
        "\\draw[->, line width=1pt] (%s,0.85)--(%s,0.85);\n"
        "\\draw[line width=1pt, dashed] (%s,0)--(%s,0.95) (%s,0)--(%s,0.95);\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
        % (xmin - 0.5, xmax + 0.6, ticks_str, a, a, c, c, a, a, c, a, a, c, c)
    )
    noidungcauhoi = "Quan sát hình vẽ mô phỏng phép toán trên trục số dưới đây.\n" + tikz

    dir1 = "trái" if a < 0 else "phải"
    dir2 = "phải" if b > 0 else "trái"
    a_par = "(%s)" % a if a < 0 else str(a)
    b_par = "(%s)" % b if b < 0 else str(b)
    neg_b_par = "(%s)" % (-b) if (-b) < 0 else str(-b)
    neg_c_par = "(%s)" % (-c) if (-c) < 0 else str(-c)

    list_nb = [
        ("\\True Mũi tên thứ nhất bắt đầu từ gốc $O$ ($0$) đi sang %s $%s$ đơn vị đến điểm $%s$" % (dir1, abs_a, a),
         "Đi từ $0$ sang %s $%s$ đơn vị ứng với số $%s$." % (dir1, abs_a, a)),
        ("Mũi tên thứ hai đi từ điểm $%s$ sang %s $%s$ đơn vị để đến điểm $%s$" % (a, dir2, abs_c, c),
         "Sai vì từ $%s$ đến $0$ là $%s$ đơn vị và từ $0$ đến $%s$ thêm $%s$ đơn vị, nên mũi tên thứ hai dài $%s$ đơn vị." % (a, abs_a, c, abs_c, abs_b))
    ]
    list_th = [
        ("\\True Hình vẽ trên mô phỏng phép cộng $%s + %s = %s$" % (a_par, b_par, c),
         "Từ $0$ đi sang %s $%s$ đơn vị ($%s$), rồi đi sang %s $%s$ đơn vị ($%s$) đến điểm $%s$: $%s + %s = %s$." % (dir1, abs_a, a, dir2, abs_b, b_par, c, a_par, b_par, c)),
        ("Hình vẽ trên mô phỏng phép cộng $%s + %s = %s$" % (a_par, neg_b_par, a - b),
         "Sai vì mũi tên thứ hai đi sang %s (chiều %s), biểu diễn số $%s$." % (dir2, "dương" if b > 0 else "âm", b))
    ]
    list_vd = [
        ("\\True Nếu từ điểm kết thúc $%s$ ta cộng thêm $%s$ thì sẽ trở về đúng gốc $O$ ($0$)" % (c, -c),
         "Ta có $%s + %s = 0$ (hai số đối nhau)." % (c, neg_c_par)),
        ("Kết quả phép tính trên trục số bằng $%s$" % (-c),
         "Sai vì mũi tên thứ hai dừng tại điểm $%s$." % c)
    ]
    if a < 0:
        sub_form = "%s - %s = %s" % (b, abs_a, c)
        sub_lg = "Theo tính chất giao hoán và quy tắc trừ: $(%s) + %s = %s + (%s) = %s - %s = %s$." % (a, b, b, a, b, abs_a, c)
    else:
        sub_form = "%s - %s = %s" % (a, abs_b, c)
        sub_lg = "Theo quy tắc trừ: $%s + (%s) = %s - %s = %s$." % (a, b, a, abs_b, c)

    list_vdc = [
        ("\\True Có thể viết phép tính tương ứng ở hình vẽ dưới dạng phép trừ là $%s$" % sub_form,
         sub_lg),
        ("Tổng độ dài hai mũi tên trên trục số là $%s$ đơn vị" % abs_b,
         "Sai vì mũi tên thứ nhất dài $%s$ đơn vị, mũi tên thứ hai dài $%s$ đơn vị, tổng cộng $%s$ đơn vị." % (abs_a, abs_b, abs_a + abs_b))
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
