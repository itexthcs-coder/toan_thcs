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

def bt_dang2_p2_b5_c6_ds6(self):
    # Dạng 2: Phân tích bài toán tìm một số biết giá trị phân số của nó (dương và âm, dạng 6.36)
    while True:
        n1 = random.choice([3, 5, 7, 8])
        m1 = random.choice([i for i in range(2, n1) if math.gcd(i, n1) == 1])
        b1 = random.choice([15, 18, 21, 25, 35])
        A = Fraction(b1 * n1, m1)
        n2 = random.choice([4, 5, 6, 8, 9])
        m2 = random.choice([i for i in range(2, n2) if math.gcd(i, n2) == 1])
        b2 = -m2 * random.choice([4, 5, 6, 8, 9])
        B = Fraction(b2 * n2, m2)
        if A.denominator > 1 and B.denominator == 1:
            break

    noidungcauhoi = ('Cho hai số $x$ và $y$ thỏa mãn: $\\dfrac{%s}{%s}$ của $x$ bằng $%s$ và $%s$ là $\\dfrac{%s}{%s}$ của $y$. Xét tính đúng, sai của các khẳng định sau:' % (
        m1, n1, b1, b2, m2, n2
    ))

    l1 = [
        ('\\True Để tìm $x$, ta thực hiện phép chia $%s : \\dfrac{%s}{%s}$' % (b1, m1, n1),
         'Đúng. Theo quy tắc tìm một số biết giá trị phân số của nó: $x = %s : \\dfrac{%s}{%s}$.' % (b1, m1, n1)),
        ('Để tìm $x$, ta thực hiện phép nhân $%s \\cdot \\dfrac{%s}{%s}$' % (b1, m1, n1),
         'Sai. Tìm một số biết $\\dfrac{%s}{%s}$ của nó bằng $%s$ phải dùng phép chia $%s : \\dfrac{%s}{%s}$.' % (m1, n1, b1, b1, m1, n1))
    ]
    l2 = [
        ('\\True Số $x$ viết dưới dạng phân số tối giản là $%s$' % _fmt_frac(A),
         'Đúng. $x = %s : \\dfrac{%s}{%s} = %s \\cdot \\dfrac{%s}{%s} = %s$.' % (b1, m1, n1, b1, n1, m1, _fmt_frac(A))),
        ('Số $x$ có giá trị bằng $%s$' % _fmt_frac(Fraction(b1 * m1, n1)),
         'Sai. Kết quả đúng là $x = %s$.' % _fmt_frac(A))
    ]
    l3 = [
        ('\\True Giá trị của số $y$ là $%s$' % _fmt_frac(B),
         'Đúng. $y = (%s) : \\dfrac{%s}{%s} = (%s) \\cdot \\dfrac{%s}{%s} = %s$.' % (b2, m2, n2, b2, n2, m2, _fmt_frac(B))),
        ('Giá trị của số $y$ là $%s$' % _fmt_frac(-B),
         'Sai. Vì $%s < 0$ nên $y = %s < 0$.' % (b2, _fmt_frac(B)))
    ]
    l4 = [
        ('\\True Tổng hai số $x + y$ bằng $%s$' % _fmt_frac(A + B),
         'Đúng. $x + y = %s + (%s) = %s$.' % (_fmt_frac(A), _fmt_frac(B), _fmt_frac(A + B))),
        ('Trong hai số $x$ và $y$, số $y$ lớn hơn số $x$',
         'Sai. Ta có $x = %s > 0 > %s = y$.' % (_fmt_frac(A), _fmt_frac(B)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
