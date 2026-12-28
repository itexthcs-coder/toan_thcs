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

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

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

def bt_dang15_p2_b4_c6_ds6(self):
    # Dạng 15: Tìm số tự nhiên n để kết quả phép chia phân số nhận giá trị nguyên
    # Construct cleanly: (p / (n + r)) : (q / m) = (p * m) / (q * (n + r)) = K / (n + r)
    while True:
        q = random.choice([2, 3, 5])
        m = random.choice([i for i in range(2, 10) if math.gcd(i, q) == 1])
        k_mult = random.choice([2, 3, 4])
        p = q * k_mult
        if math.gcd(p, m) == 1:
            K = k_mult * m  # K is composite integer
            r = random.choice([1, 2, 3])
            divs = [d for d in range(1, K + 1) if K % d == 0]
            valid_n = sorted([d - r for d in divs if d - r >= 0])
            if 2 <= len(valid_n) <= 5:
                break

    noidungcauhoi = ('Cho biểu thức $E = \\dfrac{%s}{n + %s} : \\dfrac{%s}{%s}$ với $n$ là số tự nhiên ($n \\in \\mathbb{N}$). Xét tính đúng, sai của các khẳng định sau:' % (p, r, q, m))

    valid_str = ', '.join(str(v) for v in valid_n)
    divs_str = ', '.join(str(d) for d in divs)
    l1 = [
        ('\\True Thực hiện phép chia phân số và rút gọn, ta được $E = \\dfrac{%s}{n + %s}$' % (K, r),
         'Đúng. $E = \\dfrac{%s}{n + %s} \\cdot \\dfrac{%s}{%s} = \\dfrac{%s}{n + %s}$.' % (p, r, m, q, K, r)),
        ('Thực hiện phép chia phân số, ta được $E = \\dfrac{%s}{n + %s}$' % (p * q, r),
         'Sai. Nhân với phân số nghịch đảo $\\dfrac{%s}{%s}$ được $E = \\dfrac{%s}{n + %s}$.' % (m, q, K, r))
    ]
    l2 = [
        ('\\True Để $E$ là số nguyên thì $n + %s$ phải là ước dương của $%s$' % (r, K),
         'Đúng. Vì $n \\in \\mathbb{N}$ nên $n + %s \\ge %s > 0$, do đó để $\\dfrac{%s}{n + %s} \\in \\mathbb{Z}$ thì $n + %s \\in \\text{Ư}(%s) = \\{%s\\}$.' % (r, r, K, r, r, K, divs_str)),
        ('Với $n = 0$ thì biểu thức $E$ không xác định',
         'Sai. Với $n = 0$ thì mẫu số $n + %s = %s \\neq 0$ nên $E$ hoàn toàn xác định.' % (r, r))
    ]
    l3 = [
        ('\\True Có đúng $%s$ giá trị tự nhiên của $n$ để $E$ nhận giá trị là số nguyên' % len(valid_n),
         'Đúng. Từ $n + %s \\in \\{%s\\}$ và $n \\in \\mathbb{N}$, tìm được $n \\in \\{%s\\}$, gồm $%s$ giá trị.' % (r, divs_str, valid_str, len(valid_n))),
        ('Chỉ có duy nhất $1$ giá trị $n \\in \\mathbb{N}$ để $E$ nhận giá trị nguyên',
         'Sai. Có $%s$ giá trị là $n \\in \\{%s\\}$.' % (len(valid_n), valid_str))
    ]
    l4 = [
        ('\\True Giá trị tự nhiên lớn nhất của $n$ để $E$ nguyên là $n = %s$' % valid_n[-1],
         'Đúng. Khi $n + %s = %s$ thì $n = %s$ là lớn nhất và khi đó $E = 1$.' % (r, K, valid_n[-1])),
        ('Tổng tất cả các số tự nhiên $n$ tìm được bằng $%s$' % (sum(valid_n) + 3),
         'Sai. Tổng các giá trị $n \\in \\{%s\\}$ bằng $%s$.' % (valid_str, sum(valid_n)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
