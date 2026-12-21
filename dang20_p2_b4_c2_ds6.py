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

def bt_dang20_p2_b4_c2_ds6(self):
    d = random.choice([6, 8, 9, 10, 12, 15])
    k1, k2 = random.choice([(4, 7), (3, 5), (5, 8), (4, 9), (5, 7)])
    rong = d * k1
    dai = d * k2
    divs = get_divs(d)
    num_sq = k1 * k2
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) rectangle (6,3.6);\n"
        "\\draw[line width=1pt, dashed] (1.2,0)--(1.2,3.6);\n"
        "\\draw[line width=1pt, dashed] (2.4,0)--(2.4,3.6);\n"
        "\\draw[line width=1pt, dashed] (0,1.2)--(6,1.2);\n"
        "\\draw[line width=1pt, dashed] (0,2.4)--(6,2.4);\n"
        "\\draw[line width=1pt] (0,2.4) rectangle (1.2,3.6);\n"
        "\\node at (0.6,3.0) {$x$};\n"
        "\\draw[<->, line width=1pt] (0,-0.4)--(6,-0.4) node[midway, below] {$%s\\text{ m}$};\n"
        "\\draw[<->, line width=1pt] (6.4,0)--(6.4,3.6) node[midway, right] {$%s\\text{ m}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (dai, rong)
    noidungcauhoi = "Một mảnh vườn hình chữ nhật có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$. Người ta muốn chia mảnh vườn đó thành những ô đất hình vuông bằng nhau (cạnh là số tự nhiên $x\\text{ m}$) để trồng rau sao cho vừa khít mảnh vườn.\n" % (dai, rong) + tikz
    list_nb = [
        ("\\True Độ dài cạnh ô đất hình vuông $x$ phải là ước chung của $%s$ và $%s$" % (dai, rong),
         "Để chia vừa khít cả chiều dài và chiều rộng thành các đoạn bằng nhau dài $x\\text{ m}$ thì $%s \\vdots x$ và $%s \\vdots x$, suy ra $x \\in \\text{ƯC}(%s, %s)$." % (dai, rong, dai, rong)),
        ("Có thể chọn cạnh ô đất hình vuông bằng $%s\\text{ m}$" % (d + 1),
         "Sai vì $%s$ không chia hết cho $%s$." % (dai, d + 1))
    ]
    list_th = [
        ("\\True Cạnh ô đất hình vuông lớn nhất có thể chia được là $%s\\text{ m}$" % d,
         "Cạnh ô vuông lớn nhất bằng $\\text{ƯCLN}(%s, %s) = %s\\text{ m}$." % (dai, rong, d)),
        ("Có tất cả $%s$ cách chọn độ dài cạnh $x$ (theo đơn vị mét)" % (len(divs) + 2),
         "Sai vì số cách chọn bằng số phần tử của $\\text{ƯC}(%s, %s) = \\{%s\\}$, tức là $%s$ cách." % (dai, rong, "; ".join(str(v) for v in divs), len(divs)))
    ]
    list_vd = [
        ("\\True Khi chia thành các ô vuông có cạnh lớn nhất, diện tích mỗi ô đất bằng $%s\\text{ m}^2$" % (d * d),
         "Cạnh ô vuông lớn nhất là $%s\\text{ m}$ nên diện tích mỗi ô là $%s \\cdot %s = %s\\text{ m}^2$." % (d, d, d, d * d)),
        ("Khi chia với cạnh lớn nhất, dọc theo chiều dài mảnh vườn xếp được $%s$ ô vuông" % k1,
         "Sai vì số ô theo chiều dài là $%s : %s = %s$ ô." % (dai, d, k2))
    ]
    list_vdc = [
        ("\\True Với cách chia ô vuông có cạnh lớn nhất, cả mảnh vườn chia được thành $%s$ ô đất" % num_sq,
         "Dọc chiều dài chia được $%s$ ô, dọc chiều rộng chia được $%s$ ô.\\\\Tổng số ô đất thu được là $%s \\cdot %s = %s$ ô." % (k2, k1, k2, k1, num_sq)),
        ("Nếu chia cạnh ô vuông nhỏ hơn $%s\\text{ m}$ thì số ô đất thu được sẽ ít hơn $%s$ ô" % (d, num_sq),
         "Sai vì cạnh mỗi ô nhỏ đi thì tổng số ô đất phải tăng lên nhiều hơn $%s$ ô." % num_sq)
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
