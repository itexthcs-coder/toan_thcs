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

def bt_dang12_p2_b4_c6_ds6(self):
    # Dạng 12: Đánh giá sự thay đổi của tích và thương khi nhân hoặc chia cho phân số dương
    while True:
        a = Fraction(random.choice([2, 3, 4]), random.choice([5, 7, 9]))
        c = Fraction(random.choice([2, 3, 5]), random.choice([7, 8, 9]))
        b = Fraction(random.choice([5, 7, 8]), random.choice([3, 4, 5]))
        if a < 1 and c < 1 and b > 1 and a.denominator > 1 and c.denominator > 1 and b.denominator > 1 and a != c:
            break

    ta, tb, tc = _fmt_frac(a), _fmt_frac(b), _fmt_frac(c)
    noidungcauhoi = ('Cho ba phân số dương $a = %s$, $b = %s$ và $c = %s$. Xét tính đúng, sai của các khẳng định sau:' % (ta, tb, tc))

    l1 = [
        ('\\True Tích $a \\cdot c = %s$ và nhỏ hơn $a$' % _fmt_frac(a * c),
         'Đúng. $a \\cdot c = %s < %s = a$ (vì nhân số dương $a$ với số dương $c < 1$).' % (_fmt_frac(a * c), ta)),
        ('Khi nhân phân số dương $a$ với $c = %s$, ta luôn được kết quả lớn hơn $a$' % tc,
         'Sai. Vì $0 < c = %s < 1$ nên $a \\cdot c = %s < %s = a$.' % (tc, _fmt_frac(a * c), ta))
    ]
    l2 = [
        ('\\True Thương $a : c = %s$ và lớn hơn $a$' % _fmt_frac(a / c),
         'Đúng. $a : c = %s > %s = a$ (vì chia số dương $a$ cho số dương $c < 1$).' % (_fmt_frac(a / c), ta)),
        ('Thương $a : c$ luôn nhỏ hơn tích $a \\cdot c$',
         'Sai. Vì $0 < c < 1$ nên $a : c = %s > %s = a \\cdot c$.' % (_fmt_frac(a / c), _fmt_frac(a * c)))
    ]
    l3 = [
        ('\\True Chia $b$ cho $c$ cho kết quả $b : c = %s > b$' % _fmt_frac(b / c),
         'Đúng. $b : c = %s > %s = b$.' % (_fmt_frac(b / c), tb)),
        ('Chia $a$ cho $b$ được kết quả $a : b = %s > a$' % _fmt_frac(a / b),
         'Sai. Vì $b = %s > 1$ nên $a : b = %s < %s = a$.' % (tb, _fmt_frac(a / b), ta))
    ]
    l4 = [
        ('\\True So sánh $b : c$ với $a : b$ ta được $b : c > a : b$',
         'Đúng. $b : c = %s > %s = a : b$.' % (_fmt_frac(b / c), _fmt_frac(a / b))),
        ('Tích $b \\cdot c$ bằng nghịch đảo của thương $c : b$',
         'Sai. Nghịch đảo của $c : b$ là $b : c = %s$, khác với $b \\cdot c = %s$.' % (_fmt_frac(b / c), _fmt_frac(b * c)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
