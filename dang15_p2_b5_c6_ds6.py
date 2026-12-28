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

def bt_dang15_p2_b5_c6_ds6(self):
    # Dạng 15: Tìm số tự nhiên n để giá trị phân số m/(n+r) của K nhận giá trị nguyên
    while True:
        m = random.choice([2, 3, 5])
        K_base = random.choice([6, 8, 10, 12])
        # K = K_base * m? No: (m / (n + r)) * K where gcd(m, K) == 1? Even simpler: gcd(m, r) or take m=1 or K coprime to something.
        # Better: val = K * m / (n + r) = P / (n + r) where P = m * K. Ensure all divisors of P satisfy n = d - r >= 0
        K = random.choice([4, 6, 8, 9])
        m = random.choice([i for i in [2, 3, 5] if math.gcd(i, K) == 1])
        P = K * m
        r = random.choice([1, 2, 3])
        divs = [d for d in range(1, P + 1) if P % d == 0]
        valid_n = [d - r for d in divs if d - r >= 0]
        if 3 <= len(valid_n) <= 5:
            break

    divs_str = ', '.join(str(d) for d in divs)
    valid_str = ', '.join(str(v) for v in valid_n)

    noidungcauhoi = ('Cho biểu thức $M$ biểu thị giá trị của phân số $\\dfrac{%s}{n + %s}$ của $%s$ (với $n \\in \\mathbb{N}$). Xét tính đúng, sai của các khẳng định sau:' % (
        m, r, K
    ))

    l1 = [
        ('\\True Biểu thức $M$ viết gọn theo $n$ là $M = \\dfrac{%s}{n + %s}$' % (P, r),
         'Đúng. $M = %s \\cdot \\dfrac{%s}{n + %s} = \\dfrac{%s}{n + %s}$.' % (K, m, r, P, r)),
        ('Biểu thức $M$ viết gọn theo $n$ là $M = \\dfrac{%s}{%s(n + %s)}$' % (K, m, r),
         'Sai. Tìm giá trị phân số của $%s$ phải nhân $%s$ với tử số $%s$, được $M = \\dfrac{%s}{n + %s}$.' % (K, K, m, P, r))
    ]
    l2 = [
        ('\\True Để $M$ là số nguyên với $n \\in \\mathbb{N}$ thì $n + %s$ phải là ước dương của $%s$' % (r, P),
         'Đúng. Vì $n \\in \\mathbb{N}$ nên $n + %s \\ge %s > 0$, để $M \\in \\mathbb{Z}$ thì $n + %s \\in \\text{Ư}(%s) = \\{%s\\}$.' % (r, r, r, P, divs_str)),
        ('Với $n = 0$ thì biểu thức $M$ không thể nhận giá trị nguyên' if 0 in valid_n else 'Với $n = 0$ thì $M$ nhận giá trị nguyên',
         'Sai. Khi $n = 0$, $M = \\dfrac{%s}{%s}$ %s.' % (P, r, 'là số nguyên' if P % r == 0 else 'không phải số nguyên'))
    ]
    l3 = [
        ('\\True Có đúng $%s$ số tự nhiên $n$ để $M$ nhận giá trị nguyên' % len(valid_n),
         'Đúng. Từ $n + %s \\in \\{%s\\}$ và $n \\in \\mathbb{N}$ suy ra $n \\in \\{%s\\}$, gồm $%s$ số.' % (r, divs_str, valid_str, len(valid_n))),
        ('Số tự nhiên $n$ lớn nhất để $M$ là số nguyên bằng $%s$' % P,
         'Sai. Giá trị lớn nhất của $n$ ứng với $n + %s = %s \\Rightarrow n = %s$.' % (r, P, valid_n[-1]))
    ]
    l4 = [
        ('\\True Tổng các số tự nhiên $n$ tìm được để $M \\in \\mathbb{Z}$ là $%s$' % sum(valid_n),
         'Đúng. Tổng các phần tử trong $\\{%s\\}$ là $%s$.' % (valid_str, sum(valid_n))),
        ('Khi $n = %s$ thì giá trị của $M$ bằng $%s$' % (valid_n[-1], P),
         'Sai. Khi $n = %s$ thì $n + %s = %s$, nên $M = 1$.' % (valid_n[-1], r, P))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
