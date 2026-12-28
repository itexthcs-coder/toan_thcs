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
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang1_p2_b4_c6_ds6(self):
    # Dạng 1: Phân tích phép nhân hai phân số có tử, mẫu âm và nhân số nguyên với phân số
    while True:
        k1 = random.choice([2, 3, 4])
        k2 = random.choice([2, 3, 5])
        u = random.choice([-5, -3, -2, 2, 3, 5])
        v = random.choice([3, 5, 7])
        if math.gcd(abs(u), k2) != 1 or math.gcd(v, k1) != 1:
            continue
        a = u * k1
        b = -k2 * random.choice([2, 3])
        c = -k2
        d = v * k1
        fA = Fraction(a, b) * Fraction(c, d)
        if fA.denominator > 1 and math.gcd(abs(a * c), abs(b * d)) > 1:
            break

    while True:
        m = random.choice([-9, -8, -6, -5, -4])
        g = random.choice([2, 3])
        q1 = random.choice([3, 5, 7])
        q = g * q1
        p = random.choice([i for i in range(2, 10) if math.gcd(i, q) == 1])
        if abs(m) % g == 0 and math.gcd(abs(m) // g, q1) == 1:
            fB = Fraction(m * p, q)
            if fB.denominator > 1 and fB != fA and fB != -fA:
                break

    noidungcauhoi = ('Cho hai phép tính $A = %s \\cdot %s$ và $B = %s \\cdot %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_raw_frac(a, b), _fmt_raw_frac(c, d), _fmt_int_op(m), _fmt_frac(Fraction(p, q))
    ))

    tA = _fmt_frac(fA)
    tB = _fmt_frac(fB)
    l1 = [
        ('\\True Khi thực hiện phép nhân rồi rút gọn tối giản, ta được $A = %s$' % tA,
         'Đúng. $A = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s} = %s$.' % (_fmt_int_op(a), _fmt_int_op(c), _fmt_int_op(b), d, a * c, b * d, tA)),
        ('Giá trị của $A$ bằng $%s$' % _fmt_frac(-fA),
         'Sai. Tính đúng cho kết quả $A = \\dfrac{%s}{%s} = %s$.' % (a * c, b * d, tA))
    ]
    l2 = [
        ('\\True Phép nhân số nguyên với phân số cho kết quả rút gọn $B = %s$' % tB,
         'Đúng. $B = \\dfrac{%s \\cdot %s}{%s} = \\dfrac{%s}{%s} = %s$.' % (_fmt_int_op(m), p, q, m * p, q, tB)),
        ('Để tính $B$, ta nhân cả tử và mẫu của phân số $%s$ với $%s$ nên $B = %s$' % (_fmt_frac(Fraction(p, q)), m, _fmt_raw_frac(m * p, m * q)),
         'Sai. Muốn nhân số nguyên với phân số, ta nhân số nguyên với tử và giữ nguyên mẫu nên $B = %s$.' % tB)
    ]
    sum_ab = fA + fB
    l3 = [
        ('\\True Tổng hai kết quả $A + B$ bằng $%s$' % _fmt_frac(sum_ab),
         'Đúng. $A + B = %s + %s = %s$.' % (tA, tB, _fmt_frac(sum_ab))),
        ('Tổng hai kết quả $A + B$ là một số nguyên',
         'Sai. $A + B = %s + %s = %s$ %s.' % (tA, tB, _fmt_frac(sum_ab), 'là một số nguyên' if sum_ab.denominator == 1 else 'không phải là số nguyên'))
    ] if sum_ab.denominator != 1 else [
        ('\\True Tổng hai kết quả $A + B = %s$ là một số nguyên' % _fmt_frac(sum_ab),
         'Đúng. $A + B = %s + %s = %s \\in \\mathbb{Z}$.' % (tA, tB, _fmt_frac(sum_ab))),
        ('Tổng hai kết quả $A + B$ bằng $%s$' % _fmt_frac(sum_ab + Fraction(1, 2)),
         'Sai. Tổng đúng là $A + B = %s$.' % _fmt_frac(sum_ab))
    ]
    sym = '>' if fA > fB else '<'
    l4 = [
        ('\\True So sánh giá trị hai biểu thức ta được $A %s B$' % sym,
         'Đúng. Vì $%s %s %s$ nên $A %s B$.' % (tA, sym, tB, sym)),
        ('So sánh giá trị hai biểu thức ta được $A %s B$' % ('<' if sym == '>' else '>'),
         'Sai. Thực tế $A = %s %s %s = B$.' % (tA, sym, tB))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
