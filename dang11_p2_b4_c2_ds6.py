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

def bt_dang11_p2_b4_c2_ds6(self):
    p = random.choice([2, 3, 4, 5])
    n0 = random.randint(3, 12)
    A0 = p * n0 + 1
    B0 = (p + 1) * n0 + 1
    m = random.choice([2, 3])
    noidungcauhoi = "Với mỗi số tự nhiên $n \\in \\mathbb{N}^*$, xét các phân số $P = \\dfrac{%sn + 1}{%sn + 1}$ và $Q = \\dfrac{%sn + %s}{%sn + %s}$." % (p, p + 1, m, 2 * m, 2 * m, 4 * m)
    list_nb = [
        ("\\True Với $n = %s$, phân số $P$ có giá trị là $\\dfrac{%s}{%s}$" % (n0, A0, B0),
         "Thay $n = %s$ vào $P$, ta có tử số là $%s \\cdot %s + 1 = %s$ và mẫu số là $%s \\cdot %s + 1 = %s$." % (n0, p, n0, A0, p + 1, n0, B0)),
        ("Với mọi $n \\in \\mathbb{N}^*$, phân số $Q$ luôn là phân số tối giản" % (),
         "Sai vì tử số là $%s(n + 2)$ và mẫu số là $%s(n + 2)$, luôn cùng chia hết cho $n + 2 > 1$." % (m, 2 * m))
    ]
    list_th = [
        ("\\True Gọi $d = \\text{ƯCLN}(%sn + 1, %sn + 1)$, khi đó $(%s(%sn + 1) - %s(%sn + 1)) \\vdots d$" % (p, p + 1, p + 1, p, p, p + 1),
         "Vì $(%sn + 1) \\vdots d$ và $(%sn + 1) \\vdots d$ nên hiệu của bội hai số đó cũng chia hết cho $d$." % (p, p + 1)),
        ("Với $n = %s$, hai số $%sn + 1$ và $%sn + 1$ có ước chung lớn nhất bằng $2$" % (n0, p, p + 1),
         "Sai vì $\\text{ƯCLN}(%s, %s) = 1$." % (A0, B0))
    ]
    list_vd = [
        ("\\True Phân số $P = \\dfrac{%sn + 1}{%sn + 1}$ là phân số tối giản với mọi $n \\in \\mathbb{N}^*$" % (p, p + 1),
         "Gọi $d = \\text{ƯCLN}(%sn + 1, %sn + 1)$. Ta có $(%s(%sn + 1) - %s(%sn + 1)) = 1 \\vdots d$, suy ra $d = 1$.\\\\Vậy $P$ luôn tối giản." % (p, p + 1, p + 1, p, p, p + 1)),
        ("Phân số $Q$ sau khi rút gọn về tối giản phụ thuộc vào giá trị của $n$" % (),
         "Sai vì $Q = \\dfrac{%s(n + 2)}{%s(n + 2)} = \\dfrac{1}{2}$ không phụ thuộc vào $n$." % (m, 2 * m))
    ]
    list_vdc = [
        ("\\True Với mọi $n \\in \\mathbb{N}^*$, phân số $Q$ luôn rút gọn được thành $\\dfrac{1}{2}$" % (),
         "Ta có $\\dfrac{%sn + %s}{%sn + %s} = \\dfrac{%s(n + 2)}{%s(n + 2)} = \\dfrac{1}{2}$ (do $n + 2 \\neq 0$)." % (m, 2 * m, 2 * m, 4 * m, m, 2 * m)),
        ("Tổng của tử số và mẫu số của $P$ khi $n = %s$ bằng $%s$" % (n0, A0 + B0 + 3),
         "Sai vì với $n = %s$, tổng tử và mẫu của $P$ là $%s + %s = %s$." % (n0, A0, B0, A0 + B0))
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
