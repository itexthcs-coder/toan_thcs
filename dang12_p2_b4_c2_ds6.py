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

def bt_dang12_p2_b4_c2_ds6(self):
    d = random.choice([6, 8, 9, 10, 12, 15])
    K = random.choice([7, 8, 9, 10, 11])
    S = d * K
    coprime_pairs = [(x, K - x) for x in range(1, K // 2 + 1) if math.gcd(x, K - x) == 1]
    ab_pairs = [(d * x, d * y) for (x, y) in coprime_pairs]
    max_pair = ab_pairs[0]
    min_diff_pair = ab_pairs[-1]
    noidungcauhoi = "Tìm các cặp số tự nhiên $(a; b)$ với $a \\le b$ thỏa mãn $a + b = %s$ và $\\text{ƯCLN}(a, b) = %s$." % (S, d)
    list_nb = [
        ("\\True Khi đặt $a = %s x$ và $b = %s y$ thì $x + y = %s$" % (d, d, K),
         "Vì $\\text{ƯCLN}(a, b) = %s$ nên $a = %sx, b = %sy$ với $\\text{ƯCLN}(x, y) = 1$, suy ra $%s(x + y) = %s$ hay $x + y = %s$." % (d, d, d, d, S, K)),
        ("Cặp số $(x; y)$ có thể có ước chung lớn nhất bằng $2$" % (),
         "Sai vì nếu $\\text{ƯCLN}(x, y) \\ge 2$ thì $\\text{ƯCLN}(a, b)$ sẽ lớn hơn $%s$." % d)
    ]
    list_th = [
        ("\\True Cặp $(a; b) = (%s; %s)$ là một nghiệm thỏa mãn bài toán" % (max_pair[0], max_pair[1]),
         "Với $x = 1, y = %s$ ta có $\\text{ƯCLN}(1, %s) = 1$, nên $(a; b) = (%s; %s)$ thỏa mãn." % (K - 1, K - 1, max_pair[0], max_pair[1])),
        ("Với $K = %s$, có thể chọn $x = %s, y = %s$ nếu $x$ và $y$ không cần nguyên tố cùng nhau" % (K, 2, K - 2) if K % 2 == 0 else ("Cặp số $(a; b)$ có đúng $%s$ cặp thỏa mãn đề bài" % (len(ab_pairs) + 2)),
         "Sai vì $a + b = %s$ và $\\text{ƯCLN}(a, b) = %s$ bắt buộc $\\text{ƯCLN}(x, y) = 1$, chỉ cho đúng $%s$ cặp thỏa mãn." % (S, d, len(ab_pairs)))
    ]
    list_vd = [
        ("\\True Có tất cả $%s$ cặp số tự nhiên $(a; b)$ thỏa mãn điều kiện $a \\le b$" % len(ab_pairs),
         "Các cặp $(x; y)$ thỏa mãn $1 \\le x \\le y$, $x + y = %s$, $\\text{ƯCLN}(x, y) = 1$ là %s, tương ứng với $%s$ cặp $(a; b)$." % (K, ", ".join("(%s; %s)" % p for p in coprime_pairs), len(ab_pairs))),
        ("Hiệu $b - a$ lớn nhất trong các cặp thỏa mãn bằng $%s$" % (max_pair[1] - max_pair[0] + d),
         "Sai vì hiệu $b - a$ lớn nhất ứng với $(a; b) = (%s; %s)$, bằng $%s - %s = %s$." % (max_pair[0], max_pair[1], max_pair[1], max_pair[0], max_pair[1] - max_pair[0]))
    ]
    list_vdc = [
        ("\\True Cặp số $(a; b)$ có hiệu $b - a$ nhỏ nhất là $(%s; %s)$" % (min_diff_pair[0], min_diff_pair[1]),
         "Trong các cặp %s, cặp $(%s; %s)$ có hiệu nhỏ nhất bằng $%s$." % (", ".join("(%s; %s)" % p for p in ab_pairs), min_diff_pair[0], min_diff_pair[1], min_diff_pair[1] - min_diff_pair[0])),
        ("Tích $a \\cdot b$ lớn nhất trong các cặp tìm được bằng $%s$" % (max_pair[0] * max_pair[1]),
         "Sai vì tích $a \\cdot b$ lớn nhất ứng với cặp $(%s; %s)$ có tổng giữ nguyên và hai số gần nhau nhất, bằng $%s$." % (min_diff_pair[0], min_diff_pair[1], min_diff_pair[0] * min_diff_pair[1]))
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
