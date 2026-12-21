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

def bt_dang13_p2_b4_c2_ds6(self):
    d = random.choice([4, 5, 6, 8, 10])
    M = random.choice([12, 15, 20, 24, 30])
    P = d * d * M
    coprime_pairs = [(x, M // x) for x in range(1, int(M ** 0.5) + 1) if M % x == 0 and math.gcd(x, M // x) == 1]
    ab_pairs = [(d * x, d * y) for (x, y) in coprime_pairs]
    sums = [a + b for (a, b) in ab_pairs]
    min_sum = min(sums)
    max_sum = max(sums)
    noidungcauhoi = "Tìm các cặp số tự nhiên $(a; b)$ với $a \\le b$ thỏa mãn $a \\cdot b = %s$ và $\\text{ƯCLN}(a, b) = %s$." % (P, d)
    list_nb = [
        ("\\True Đặt $a = %s x, b = %s y$ với $\\text{ƯCLN}(x, y) = 1$, ta có $x \\cdot y = %s$" % (d, d, M),
         "Thay $a = %sx, b = %sy$ vào $a \\cdot b = %s$, ta được $%s x y = %s$, suy ra $x \\cdot y = %s$." % (d, d, P, d * d, P, M)),
        ("Tích $x \\cdot y$ bằng $\\dfrac{%s}{%s} = %s$" % (P, d, P // d),
         "Sai vì $a \\cdot b = (%sx) \\cdot (%sy) = %s \\cdot xy$ nên phải chia cho $%s^2 = %s$." % (d, d, d * d, d, d * d))
    ]
    list_th = [
        ("\\True Cặp $(%s; %s)$ luôn là một nghiệm thỏa mãn đề bài" % (d, d * M),
         "Với $x = 1, y = %s$ thì $\\text{ƯCLN}(1, %s) = 1$, cho cặp $(a; b) = (%s; %s)$ thỏa mãn." % (M, M, d, d * M)),
        ("Giá trị lớn nhất của tổng $a + b$ là $%s$" % (min_sum),
         "Sai vì tổng lớn nhất ứng với cặp $(%s; %s)$, bằng $%s + %s = %s$." % (d, d * M, d, d * M, max_sum))
    ]
    list_vd = [
        ("\\True Có đúng $%s$ cặp số tự nhiên $(a; b)$ với $a \\le b$ thỏa mãn bài toán" % len(ab_pairs),
         "Các cặp $(x; y)$ thỏa mãn $x \\le y, xy = %s$ và $\\text{ƯCLN}(x, y) = 1$ là %s, ứng với $%s$ cặp $(a; b)$." % (M, ", ".join("(%s; %s)" % p for p in coprime_pairs), len(ab_pairs))),
        ("Mọi cặp $(x; y)$ là ước của $%s$ sao cho $xy = %s$ đều cho nghiệm $(a; b)$ thỏa mãn $\\text{ƯCLN}(a, b) = %s$" % (M, M, d),
         "Sai vì phải loại những cặp $(x; y)$ không nguyên tố cùng nhau (nếu có) và đối chiếu $\\text{ƯCLN}(x, y) = 1$; tổng số cặp đúng là $%s$." if len(coprime_pairs) < len([x for x in range(1, int(M ** 0.5) + 1) if M % x == 0]) else "Sai vì tổng số cặp có cả trường hợp $x$ và $y$ vượt quá $M$ là vô lí; chỉ có $%s$ cặp khác với $%s$." % (len(ab_pairs) + 1, len(ab_pairs)))
    ]
    # Ensure false statement in list_vd is always unequivocally false for any M (15 has no non-coprime divisor pairs!)
    list_vd[1] = (
        "Chỉ có duy nhất $1$ cặp số tự nhiên $(a; b)$ thỏa mãn $a \\le b$ của bài toán",
        "Sai vì có tất cả $%s$ cặp $(a; b)$ là %s." % (len(ab_pairs), ", ".join("(%s; %s)" % p for p in ab_pairs))
    )
    list_vdc = [
        ("\\True Tổng $a + b$ nhỏ nhất trong các cặp tìm được bằng $%s$" % min_sum,
         "Tính tổng các cặp %s ta tìm được giá trị nhỏ nhất của $a + b$ là $%s$." % (", ".join("(%s; %s)" % p for p in ab_pairs), min_sum)),
        ("Tích $a \\cdot b$ chia hết cho $%s$ nhưng không chia hết cho $%s$" % (d, d * d),
         "Sai vì $a \\vdots %s$ và $b \\vdots %s$ nên $a \\cdot b = %s$ chắc chắn chia hết cho $%s^2 = %s$." % (d, d, P, d, d * d))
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
