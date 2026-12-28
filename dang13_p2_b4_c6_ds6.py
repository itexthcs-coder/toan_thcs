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

def bt_dang13_p2_b4_c6_ds6(self):
    # Dạng 13: Tìm số nguyên x thỏa mãn bất đẳng thức kép chứa tích và thương phân số
    while True:
        a1 = Fraction(random.choice([-7, -5, -3]), random.choice([2, 4]))
        a2 = Fraction(random.choice([3, 5, 7]), random.choice([2, 3, 5]))
        left = a1 * a2
        c1 = Fraction(random.choice([3, 5, 7]), random.choice([2, 4]))
        c2 = Fraction(random.choice([2, 3]), random.choice([5, 7]))
        right = c1 / c2
        if left.denominator > 1 and right.denominator > 1 and left < -1 and right > 2:
            ints = [k for k in range(math.floor(left), math.ceil(right) + 1) if left < k < right]
            if 3 <= len(ints) <= 7:
                break

    noidungcauhoi = ('Tìm các số nguyên $x$ thỏa mãn bất đẳng thức $%s \\cdot %s < x < %s : %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_frac(a1), _fmt_frac(a2), _fmt_frac(c1), _fmt_frac(c2)
    ))

    ints_str = ', '.join(str(k) for k in ints)
    l1 = [
        ('\\True Kết quả phép nhân ở vế trái là $%s$' % _fmt_frac(left),
         'Đúng. $%s \\cdot %s = %s$.' % (_fmt_frac(a1), _fmt_frac(a2), _fmt_frac(left))),
        ('Kết quả phép nhân ở vế trái là $%s$' % _fmt_frac(-left),
         'Sai. Tích của một phân số âm và một phân số dương là số âm, bằng $%s$.' % _fmt_frac(left))
    ]
    l2 = [
        ('\\True Kết quả phép chia ở vế phải là $%s$' % _fmt_frac(right),
         'Đúng. $%s : %s = %s \\cdot %s = %s$.' % (_fmt_frac(c1), _fmt_frac(c2), _fmt_frac(c1), _fmt_frac(Fraction(1) / c2), _fmt_frac(right))),
        ('Kết quả phép chia ở vế phải là $%s$' % _fmt_frac(c1 * c2),
         'Sai. Phép chia ở vế phải cho kết quả $%s$.' % _fmt_frac(right))
    ]
    l3 = [
        ('\\True Có tất cả $%s$ số nguyên $x$ thỏa mãn điều kiện bài toán' % len(ints),
         'Đúng. Các số nguyên $x$ thỏa mãn $%s < x < %s$ là $%s$, gồm $%s$ số.' % (_fmt_frac(left), _fmt_frac(right), ints_str, len(ints))),
        ('Có tất cả $%s$ số nguyên $x$ thỏa mãn điều kiện bài toán' % (len(ints) + 1),
         'Sai. Các số nguyên $x$ thỏa mãn $%s < x < %s$ là $%s$, chỉ có $%s$ số.' % (_fmt_frac(left), _fmt_frac(right), ints_str, len(ints)))
    ]
    l4 = [
        ('\\True Giá trị nguyên lớn nhất của $x$ là $%s$ và giá trị nguyên nhỏ nhất là $%s$' % (ints[-1], ints[0]),
         'Đúng. Trong tập $\\{%s\\}$, số lớn nhất là $%s$ và số nhỏ nhất là $%s$.' % (ints_str, ints[-1], ints[0])),
        ('Tổng tất cả các số nguyên $x$ tìm được bằng $%s$' % (sum(ints) + 2),
         'Sai. Tổng các số nguyên thỏa mãn là $%s$.' % sum(ints))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
