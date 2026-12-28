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

def bt_dang6_p2_b5_c6_ds6(self):
    # Dạng 6: Tìm x biết x + (m/n)x = a và y - (p/q)y = b
    while True:
        n1 = random.choice([3, 4, 5, 7])
        m1 = random.choice([i for i in range(1, n1) if math.gcd(i, n1) == 1])
        c1 = Fraction(n1 + m1, n1)
        x_val = n1 * random.choice([3, 4, 5, 6])
        a = int(x_val * c1)

        n2 = random.choice([4, 5, 7, 8])
        m2 = random.choice([i for i in range(1, n2) if math.gcd(i, n2) == 1])
        c2 = Fraction(n2 - m2, n2)
        y_val = n2 * random.choice([3, 4, 5, 6])
        b = int(y_val * c2)
        if x_val != y_val:
            break

    noidungcauhoi = ('Tìm hai số $x$ và $y$, biết tổng của $x$ và $\\dfrac{%s}{%s}$ của $x$ bằng $%s$, còn hiệu của $y$ và $\\dfrac{%s}{%s}$ của $y$ bằng $%s$. Xét tính đúng, sai của các khẳng định sau:' % (
        m1, n1, a, m2, n2, b
    ))

    l1 = [
        ('\\True Biểu thức tìm $x$ viết gọn thành $%s \\cdot x = %s$' % (_fmt_frac(c1), a),
         'Đúng. $x + \\dfrac{%s}{%s} x = \\left(1 + \\dfrac{%s}{%s}\\right) x = %s x = %s$.' % (m1, n1, m1, n1, _fmt_frac(c1), a)),
        ('Biểu thức tìm $x$ viết gọn thành $\\dfrac{%s}{%s} \\cdot x = %s$' % (m1, n1, a),
         'Sai. Tổng của $x$ và $\\dfrac{%s}{%s}x$ là $%s x = %s$.' % (m1, n1, _fmt_frac(c1), a))
    ]
    l2 = [
        ('\\True Giá trị của $x$ tìm được là $%s$' % x_val,
         'Đúng. $x = %s : %s = %s$.' % (a, _fmt_frac(c1), x_val)),
        ('Giá trị của $x$ tìm được là $%s$' % ((a * n1) // m1 if (a * n1) % m1 == 0 else x_val + 5),
         'Sai. Ta tính $x = %s : %s = %s$.' % (a, _fmt_frac(c1), x_val))
    ]
    l3 = [
        ('\\True Hiệu của $y$ và $\\dfrac{%s}{%s}y$ bằng $%s y$, từ đó tìm được $y = %s$' % (m2, n2, _fmt_frac(c2), y_val),
         'Đúng. $y - \\dfrac{%s}{%s} y = %s y = %s \\Rightarrow y = %s : %s = %s$.' % (m2, n2, _fmt_frac(c2), b, b, _fmt_frac(c2), y_val)),
        ('Giá trị của $y$ bằng $%s$' % (b - (b // n2) * m2 if b % n2 == 0 else y_val - 4),
         'Sai. Phải chia $%s$ cho $%s$, được $y = %s$.' % (b, _fmt_frac(c2), y_val))
    ]
    sym = '>' if x_val > y_val else '<'
    l4 = [
        ('\\True So sánh hai số tìm được ta có $x %s y$' % sym,
         'Đúng. Vì $%s %s %s$.' % (x_val, sym, y_val)),
        ('Tổng $x + y$ bằng $%s$' % (x_val + y_val + 10),
         'Sai. $x + y = %s + %s = %s$.' % (x_val, y_val, x_val + y_val))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
