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

def bt_dang11_p2_b4_c6_ds6(self):
    # Dạng 11: Phân tích phép nhân và phép chia hai hỗn số dương
    while True:
        q1 = random.choice([1, 2, 3])
        b1 = random.choice([3, 4, 5])
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        q2 = random.choice([1, 2, 3])
        b2 = random.choice([2, 3, 5])
        r2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        f1 = Fraction(q1 * b1 + r1, b1)
        f2 = Fraction(q2 * b2 + r2, b2)
        prod = f1 * f2
        quot = f1 / f2
        if f1 != f2 and prod.denominator > 1 and quot.denominator > 1:
            break

    h1_tex = '%s\\dfrac{%s}{%s}' % (q1, r1, b1)
    h2_tex = '%s\\dfrac{%s}{%s}' % (q2, r2, b2)
    wrong_mul = Fraction(q1 * q2) + Fraction(r1, b1) * Fraction(r2, b2)

    noidungcauhoi = ('Cho hai hỗn số dương $A = %s$ và $B = %s$. Xét tính đúng, sai của các khẳng định sau:' % (h1_tex, h2_tex))

    l1 = [
        ('\\True Đổi hai hỗn số ra phân số, ta được $A = %s$ và $B = %s$' % (_fmt_frac(f1), _fmt_frac(f2)),
         'Đúng. $A = \\dfrac{%s \\cdot %s + %s}{%s} = %s$ và $B = \\dfrac{%s \\cdot %s + %s}{%s} = %s$.' % (q1, b1, r1, b1, _fmt_frac(f1), q2, b2, r2, b2, _fmt_frac(f2))),
        ('Đổi hỗn số $A$ ra phân số ta được $A = \\dfrac{%s}{%s}$' % (q1 * r1 + b1, b1),
         'Sai. Tử số là $%s \\cdot %s + %s = %s$, nên $A = %s$.' % (q1, b1, r1, f1.numerator, _fmt_frac(f1)))
    ]
    l2 = [
        ('\\True Tích của hai hỗn số $A \\cdot B$ viết dưới dạng phân số tối giản là $%s$' % _fmt_frac(prod),
         'Đúng. $A \\cdot B = %s \\cdot %s = %s$.' % (_fmt_frac(f1), _fmt_frac(f2), _fmt_frac(prod))),
        ('Có thể tính nhanh $A \\cdot B$ bằng cách lấy phần nguyên nhân phần nguyên và phần phân số nhân phần phân số, được kết quả $%s$' % _fmt_frac(wrong_mul),
         'Sai. Không được tách nhân riêng phần nguyên và phần phân số; kết quả đúng là $%s$.' % _fmt_frac(prod))
    ]
    l3 = [
        ('\\True Thương của phép chia $A : B$ bằng $%s$' % _fmt_frac(quot),
         'Đúng. $A : B = %s : %s = %s \\cdot %s = %s$.' % (_fmt_frac(f1), _fmt_frac(f2), _fmt_frac(f1), _fmt_frac(Fraction(1) / f2), _fmt_frac(quot))),
        ('Thương của phép chia $A : B$ bằng $%s$' % _fmt_frac(f2 / f1),
         'Sai. Phép chia là $A : B = %s$.' % _fmt_frac(quot))
    ]
    l4 = [
        ('\\True Viết tích $A \\cdot B$ dưới dạng hỗn số dương ta được $%s$' % _fmt_mixed(prod),
         'Đúng. Chia $%s$ cho $%s$ được thương $%s$ dư $%s$, nên $%s = %s$.' % (prod.numerator, prod.denominator, prod.numerator // prod.denominator, prod.numerator % prod.denominator, _fmt_frac(prod), _fmt_mixed(prod))),
        ('Tích $A \\cdot B$ nhỏ hơn $B$',
         'Sai. Vì $A = %s > 1$ và $B > 0$ nên $A \\cdot B > B$.' % h1_tex)
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
