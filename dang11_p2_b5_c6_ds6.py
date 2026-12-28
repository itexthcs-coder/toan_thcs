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

def bt_dang11_p2_b5_c6_ds6(self):
    # Dạng 11: Tính hợp lý biểu thức cộng và nhân phân phối (mở rộng Bài 6.45)
    while True:
        m = random.choice([11, 13, 14, 17])
        k = random.choice([i for i in [9, 13, 15, 19] if i != m])
        a1 = random.choice([-5, -3, -2])
        a2 = -2 * m - a1
        b1 = random.choice([2, 3, 4])
        b2 = k - b1
        if math.gcd(abs(a1), m) == 1 and math.gcd(abs(a2), m) == 1 and math.gcd(b1, k) == 1 and math.gcd(abs(b2), k) == 1:
            A_val = Fraction(a1 + a2, m) + Fraction(b1 + b2, k)
            break

    while True:
        fa = Fraction(random.choice([4, 5, 7]), random.choice([3, 6, 8]))
        p = random.choice([15, 25])
        c1 = random.choice([i for i in range(4, 12) if math.gcd(i, p) == 1])
        c2 = 2 * p + c1
        if fa.denominator > 1 and math.gcd(c2, p) == 1:
            B_val = fa * Fraction(c1 + c2 - c1, p)
            break

    noidungcauhoi = ('Cho hai biểu thức $A = %s + %s + %s + %s$ và $B = %s \\cdot %s + %s \\cdot %s - %s \\cdot %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_frac(Fraction(a1, m)), _fmt_frac(Fraction(b1, k)), _fmt_frac(Fraction(a2, m)), _fmt_frac(Fraction(b2, k)),
        _fmt_frac(fa), _fmt_frac(Fraction(c1, p)), _fmt_frac(fa), _fmt_frac(Fraction(c2, p)), _fmt_frac(fa), _fmt_frac(Fraction(c1, p))
    ))

    l1 = [
        ('\\True Khi nhóm các phân số cùng mẫu ở $A$, ta được $%s + %s = -2$' % (_fmt_frac(Fraction(a1, m)), _fmt_frac(Fraction(a2, m))),
         'Đúng. $%s + %s = \\dfrac{%s}{%s} = -2$.' % (_fmt_frac(Fraction(a1, m)), _fmt_frac(Fraction(a2, m)), a1 + a2, m)),
        ('Tổng hai phân số có mẫu $%s$ trong $A$ bằng $2$' % m,
         'Sai. $%s + %s = -2$.' % (_fmt_frac(Fraction(a1, m)), _fmt_frac(Fraction(a2, m))))
    ]
    l2 = [
        ('\\True Giá trị của biểu thức $A$ bằng $%s$' % _fmt_frac(A_val),
         'Đúng. $A = -2 + 1 = %s$.' % _fmt_frac(A_val)),
        ('Giá trị của biểu thức $A$ là số nguyên dương',
         'Sai. $A = %s < 0$.' % _fmt_frac(A_val))
    ]
    l3 = [
        ('\\True Rút gọn biểu thức $B$ bằng tính chất phân phối ta được $B = %s \\cdot 2 = %s$' % (_fmt_frac(fa), _fmt_frac(B_val)),
         'Đúng. $B = %s \\cdot \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right) = %s \\cdot 2 = %s$.' % (_fmt_frac(fa), c1, p, c2, p, c1, p, _fmt_frac(fa), _fmt_frac(B_val))),
        ('Giá trị của biểu thức $B$ bằng $%s$' % _fmt_frac(fa),
         'Sai. Kết quả trong ngoặc là $\\dfrac{%s}{%s} = 2$, nên $B = %s$.' % (c2, p, _fmt_frac(B_val)))
    ]
    l4 = [
        ('\\True Tổng $A + B$ bằng $%s$' % _fmt_frac(A_val + B_val),
         'Đúng. $A + B = (%s) + %s = %s$.' % (_fmt_frac(A_val), _fmt_frac(B_val), _fmt_frac(A_val + B_val))),
        ('Hiệu $B - A$ bằng $%s$' % _fmt_frac(B_val + A_val),
         'Sai. $B - A = %s - (%s) = %s$.' % (_fmt_frac(B_val), _fmt_frac(A_val), _fmt_frac(B_val - A_val)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
