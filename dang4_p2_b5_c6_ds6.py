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

def bt_dang4_p2_b5_c6_ds6(self):
    # Dạng 4: Tìm giá trị phân số của hỗn số dương và tìm số biết giá trị phân số là hỗn số
    while True:
        q1 = random.choice([1, 2, 3])
        k1 = random.choice([3, 4, 5])
        r1 = random.choice([i for i in range(1, k1) if math.gcd(i, k1) == 1])
        H1 = Fraction(q1 * k1 + r1, k1)
        f1 = Fraction(random.choice([2, 3, 4]), random.choice([5, 7, 9]))
        A = H1 * f1

        q2 = random.choice([1, 2, 3])
        k2 = random.choice([2, 3, 5])
        r2 = random.choice([i for i in range(1, k2) if math.gcd(i, k2) == 1])
        H2 = Fraction(q2 * k2 + r2, k2)
        f2 = Fraction(random.choice([2, 3, 5]), random.choice([3, 4, 7]))
        B = H2 / f2
        if f1.denominator > 1 and f2.denominator > 1 and A.denominator > 1 and B.denominator > 1 and A != B:
            break

    h1_tex = '%s\\dfrac{%s}{%s}' % (q1, r1, k1)
    h2_tex = '%s\\dfrac{%s}{%s}' % (q2, r2, k2)

    noidungcauhoi = ('Cho số $A$ bằng $%s$ của hỗn số $%s$, và $B$ là số có $%s$ của nó bằng hỗn số $%s$. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_frac(f1), h1_tex, _fmt_frac(f2), h2_tex
    ))

    l1 = [
        ('\\True Đổi hai hỗn số đã cho ra phân số, ta được $%s = %s$ và $%s = %s$' % (h1_tex, _fmt_frac(H1), h2_tex, _fmt_frac(H2)),
         'Đúng. $%s = \\dfrac{%s}{%s}$ và $%s = \\dfrac{%s}{%s}$.' % (h1_tex, H1.numerator, H1.denominator, h2_tex, H2.numerator, H2.denominator)),
        ('Đổi hỗn số $%s$ ra phân số ta được $\\dfrac{%s}{%s}$' % (h1_tex, q1 * r1 + k1, k1),
         'Sai. $%s = \\dfrac{%s \\cdot %s + %s}{%s} = %s$.' % (h1_tex, q1, k1, r1, k1, _fmt_frac(H1)))
    ]
    l2 = [
        ('\\True Giá trị của $A$ viết dưới dạng phân số tối giản là $%s$' % _fmt_frac(A),
         'Đúng. $A = %s \\cdot %s = %s$.' % (_fmt_frac(H1), _fmt_frac(f1), _fmt_frac(A))),
        ('Giá trị của $A$ bằng $%s$' % _fmt_frac(H1 / f1),
         'Sai. Phải lấy $%s$ nhân với $%s$, được $A = %s$.' % (_fmt_frac(H1), _fmt_frac(f1), _fmt_frac(A)))
    ]
    l3 = [
        ('\\True Giá trị của $B$ viết dưới dạng phân số tối giản là $%s$' % _fmt_frac(B),
         'Đúng. $B = %s : %s = %s \\cdot %s = %s$.' % (_fmt_frac(H2), _fmt_frac(f2), _fmt_frac(H2), _fmt_frac(Fraction(1) / f2), _fmt_frac(B))),
        ('Giá trị của $B$ bằng $%s$' % _fmt_frac(H2 * f2),
         'Sai. Muốn tìm $B$ phải lấy $%s$ chia cho $%s$, được $B = %s$.' % (_fmt_frac(H2), _fmt_frac(f2), _fmt_frac(B)))
    ]
    sym_ab = '>' if A > B else '<'
    l4 = [
        ('\\True Tích $A \\cdot B$ bằng $%s$' % _fmt_frac(A * B),
         'Đúng. $A \\cdot B = %s \\cdot %s = %s$.' % (_fmt_frac(A), _fmt_frac(B), _fmt_frac(A * B))),
        ('Số $A$ %s số $B$' % ('nhỏ hơn' if A > B else 'lớn hơn'),
         'Sai. Ta có $A = %s %s %s = B$.' % (_fmt_frac(A), sym_ab, _fmt_frac(B)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
