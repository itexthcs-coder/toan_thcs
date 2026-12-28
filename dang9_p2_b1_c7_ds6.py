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


def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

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

def bt_dang9_p2_b1_c7_ds6(self):
    # Dạng 9: Phân tích tập hợp các số nguyên nằm giữa hai số thập phân âm
    left_int = -random.choice([4, 5, 6])
    right_int = left_int + random.choice([2, 3])
    # x = left_int + 0.15 -> e.g. if left_int=-5 -> -5 + 0.15 = -4.85 -> integers strictly between are -4, -3, ...
    # Actually let x = -(abs(left_int)*100 + fp_l)/100 so x is slightly LESS than left_int, wait:
    # Let's make left_bound = left_int - random.choice([0.15, 0.25, 0.35]) -> strictly smaller than left_int, e.g. -5.25
    # and right_bound = right_int + random.choice([0.15, 0.45]) -> e.g. if right_int=-2, right_bound=-1.55 or -2.0 + 0.35 = -1.65
    # Cleanest: x_100 = (left_int * 100) - random.choice([15, 25, 35]) (e.g. -525 -> -5,25)
    # y_100 = (right_int * 100) + random.choice([15, 35, 45]) (e.g. -165 -> -1,65)
    # Then integers strictly between x and y are: range(left_int, right_int + 1)!
    # Wait: left_int < 0, right_int <= -1 (e.g. -5 to -2 -> count = 4).
    if right_int >= 0:
        right_int = -1
    x100 = left_int * 100 - random.choice([15, 25, 35])
    y100 = right_int * 100 + random.choice([15, 35, 45])
    sx = _fmt_dec_int_p10(x100, 2)
    sy = _fmt_dec_int_p10(y100, 2)

    ints = list(range(left_int, right_int + 1))
    cnt = len(ints)
    min_i = ints[0]
    max_i = ints[-1]
    ints_str = ';\\;'.join(str(v) for v in ints)
    sum_i = sum(ints)

    noidungcauhoi = ('Xét các số nguyên $n$ thỏa mãn $%s < n < %s$. Xét tính đúng, sai của các khẳng định sau:' % (sx, sy))

    l1 = [
        ('\\True Số nguyên nhỏ nhất thỏa mãn điều kiện trên là $%s$' % min_i,
         'Đúng. Vì $%s < %s$ và $%s < %s$ nên số nguyên nhỏ nhất lớn hơn $%s$ là $%s$.' % (min_i - 1, sx, sx, min_i, sx, min_i)),
        ('Số nguyên nhỏ nhất thỏa mãn điều kiện trên là $%s$' % (min_i - 1),
         'Sai. Ta có $%s < %s$ nên $%s$ không thỏa mãn bất đẳng thức.' % (min_i - 1, sx, min_i - 1))
    ]
    l2 = [
        ('\\True Số nguyên lớn nhất thỏa mãn điều kiện trên là $%s$' % max_i,
         'Đúng. Vì $%s < %s < %s$ nên số nguyên lớn nhất nhỏ hơn $%s$ là $%s$.' % (max_i, sy, max_i + 1, sy, max_i)),
        ('Số nguyên lớn nhất thỏa mãn điều kiện trên là $%s$' % (max_i + 1),
         'Sai. Vì $%s > %s$ nên $%s$ không nhỏ hơn $%s$.' % (max_i + 1, sy, max_i + 1, sy))
    ]
    l3 = [
        ('\\True Có tất cả $%s$ số nguyên $n$ thỏa mãn bài toán' % cnt,
         'Đúng. Các số nguyên thỏa mãn là $%s$, gồm $%s$ số.' % (ints_str, cnt)),
        ('Có tất cả $%s$ số nguyên $n$ thỏa mãn bài toán' % (cnt - 1),
         'Sai. Liệt kê đủ ta được $%s$ số nguyên là $%s$.' % (cnt, ints_str))
    ]
    l4 = [
        ('\\True Tất cả các số nguyên $n$ tìm được đều là số nguyên âm và có tổng bằng $%s$' % sum_i,
         'Đúng. Các số tìm được là $%s$ đều âm và có tổng bằng $%s$.' % (ints_str, sum_i)),
        ('Tổng tất cả các số nguyên $n$ tìm được bằng $%s$' % (-sum_i),
         'Sai. Vì các số nguyên đều âm nên tổng của chúng phải âm, bằng $%s$.' % sum_i)
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
