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

def bt_dang3_p2_b4_c6_ds6(self):
    # Dạng 3: Phân tích quy tắc và kết quả phép chia phân số (gồm chia với số nguyên)
    while True:
        k1 = random.choice([2, 3, 4])
        k2 = random.choice([2, 3, 5])
        p = random.choice([-5, -3, -2, 2, 3, 5])
        q = random.choice([2, 3, 5, 7])
        if math.gcd(abs(p), q) != 1 or math.gcd(abs(p), k2) != 1 or math.gcd(q, k1) != 1:
            continue
        a, b = p * k1, q * k2
        c, d = -k1, k2
        f1 = Fraction(a, b)
        f2 = Fraction(c, d)
        fA = f1 / f2
        if fA.denominator > 1 and math.gcd(abs(a * d), abs(b * c)) > 1:
            break

    while True:
        m = random.choice([-8, -6, -4, 4, 6, 8])
        r = random.choice([3, 5, 7])
        s = random.choice([i for i in range(2, 10) if math.gcd(i, r) == 1])
        fC = Fraction(s, r)
        fB = Fraction(m) / fC
        if fB.denominator > 1 and abs(fB) != abs(fA):
            break

    noidungcauhoi = ('Cho hai phép chia $A = %s : %s$ và $B = %s : %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_frac(f1), _fmt_frac(f2), _fmt_int_op(m), _fmt_frac(fC)
    ))

    l1 = [
        ('\\True Biểu thức $A$ được viết thành phép nhân $%s \\cdot %s$' % (_fmt_frac(f1), _fmt_frac(Fraction(1) / f2)),
         'Đúng. Muốn chia cho $%s$, ta nhân với phân số nghịch đảo là $%s$.' % (_fmt_frac(f2), _fmt_frac(Fraction(1) / f2))),
        ('Biểu thức $A$ bằng $%s \\cdot %s$' % (_fmt_frac(Fraction(1) / f1), _fmt_frac(f2)),
         'Sai. Ta giữ nguyên số bị chia $%s$ và lấy nghịch đảo của số chia $%s$.' % (_fmt_frac(f1), _fmt_frac(f2)))
    ]
    l2 = [
        ('\\True Giá trị rút gọn của biểu thức $A$ là $%s$' % _fmt_frac(fA),
         'Đúng. $A = %s \\cdot %s = %s$.' % (_fmt_frac(f1), _fmt_frac(Fraction(1) / f2), _fmt_frac(fA))),
        ('Giá trị của biểu thức $A$ là $%s$' % _fmt_frac(f1 * f2),
         'Sai. Phép tính yêu cầu chia chứ không phải nhân trực tiếp; kết quả đúng là $A = %s$.' % _fmt_frac(fA))
    ]
    l3 = [
        ('\\True Kết quả của phép chia $B$ bằng $%s$' % _fmt_frac(fB),
         'Đúng. $B = %s \\cdot %s = %s$.' % (_fmt_int_op(m), _fmt_frac(Fraction(r, s)), _fmt_frac(fB))),
        ('Kết quả của phép chia $B$ bằng $%s$' % _fmt_frac(Fraction(m) * fC),
         'Sai. $B = %s : %s = %s \\cdot %s = %s$.' % (_fmt_int_op(m), _fmt_frac(fC), _fmt_int_op(m), _fmt_frac(Fraction(r, s)), _fmt_frac(fB)))
    ]
    prod_ab = fA * fB
    l4 = [
        ('\\True Tích của hai kết quả $A \\cdot B$ bằng $%s$' % _fmt_frac(prod_ab),
         'Đúng. $A \\cdot B = %s \\cdot %s = %s$.' % (_fmt_frac(fA), _fmt_frac(fB), _fmt_frac(prod_ab))),
        ('Thương của phép chia $A : B$ bằng $%s$' % _fmt_frac(fA / fB + Fraction(1, 2)),
         'Sai. Ta có $A : B = %s : %s = %s$.' % (_fmt_frac(fA), _fmt_frac(fB), _fmt_frac(fA / fB)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
