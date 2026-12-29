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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d, 'f')
    if '.' in s:
        ip, fp = s.split('.')
        fp = fp.rstrip('0')
        s = ip + '.' + fp if fp else ip
    if s == '-0':
        s = '0'
    neg = s.startswith('-')
    body = s[1:] if neg else s
    if '.' in body:
        ip, fp = body.split('.')
    else:
        ip, fp = body, ''
    if len(ip) >= 4:
        ip = '{:,}'.format(int(ip)).replace(',', '\\,')
    return ('-' if neg else '') + ip + (',' + fp if fp else '')


def _round_dec(d, q_str):
    q = Decimal(q_str)
    neg = d < 0
    r = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if r == 0:
        return Decimal('0')
    return -r if neg else r


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return _fmt_dec(Decimal(f.numerator))
    if f.numerator < 0:
        return '-\\dfrac{%d}{%d}' % (-f.numerator, f.denominator)
    return '\\dfrac{%d}{%d}' % (f.numerator, f.denominator)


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

def bt_dang13_p2_b4_c7_ds6(self):
    # Dạng 13: Tìm tập các số tự nhiên x thỏa mãn bất đẳng thức kép phần trăm
    m = random.choice([20, 25, 40, 50])
    xmin = randint(11, 25)
    xmax = xmin + randint(4, 9)
    A = Decimal(xmin * m) / Decimal(100) - Decimal('0.1')
    B = Decimal(xmax * m) / Decimal(100) + Decimal('0.1')
    # Check exact integers in (A*100/m, B*100/m)
    valid = [k for k in range(xmin - 2, xmax + 3) if A < Decimal(k * m) / Decimal(100) < B]
    cnt = len(valid)
    sum_v = sum(valid)

    sA, sB = _fmt_dec(A), _fmt_dec(B)
    noidungcauhoi = ('Tìm các số tự nhiên $x$ thỏa mãn bất đẳng thức kép: $%s < %d\\%% \\cdot x < %s$. Xét tính đúng, sai của các khẳng định sau:' % (sA, m, sB))
    p1 = [
        ('\\True Chia cả ba vế cho $\\dfrac{%d}{100}$ ta được $%s < x < %s$' % (m, _fmt_dec(A * 100 / m), _fmt_dec(B * 100 / m)),
         'Đúng. Vì $%s : \\dfrac{%d}{100} = %s$ và $%s : \\dfrac{%d}{100} = %s$.' % (sA, m, _fmt_dec(A * 100 / m), sB, m, _fmt_dec(B * 100 / m))),
        ('Số tự nhiên $x$ nhỏ nhất thỏa mãn điều kiện trên là $%d$' % (valid[0] + 1),
         'Sai. Số tự nhiên $x$ nhỏ nhất thỏa mãn là $%d$.' % valid[0])
    ]
    p2 = [
        ('\\True Giá trị lớn nhất của số tự nhiên $x$ thỏa mãn điều kiện là $%d$' % valid[-1],
         'Đúng. Vì $x < %s$ nên số tự nhiên lớn nhất là $%d$.' % (_fmt_dec(B * 100 / m), valid[-1])),
        ('Giá trị lớn nhất của số tự nhiên $x$ thỏa mãn điều kiện là $%d$' % (valid[-1] + 1),
         'Sai. Với $x = %d$ thì $%d\\%% \\cdot %d = %s > %s$, không thỏa mãn.' % (valid[-1] + 1, m, valid[-1] + 1, _fmt_dec(Decimal((valid[-1] + 1) * m) / 100), sB))
    ]
    p3 = [
        ('\\True Có tất cả $%d$ số tự nhiên $x$ thỏa mãn bất đẳng thức trên' % cnt,
         'Đúng. Các số tự nhiên $x$ từ $%d$ đến $%d$ gồm $%d - %d + 1 = %d$ số.' % (valid[0], valid[-1], valid[-1], valid[0], cnt)),
        ('Có tất cả $%d$ số tự nhiên $x$ thỏa mãn bất đẳng thức trên' % (cnt - 1),
         'Sai. Từ $%d$ đến $%d$ có $%d$ số tự nhiên.' % (valid[0], valid[-1], cnt))
    ]
    p4 = [
        ('\\True Tổng tất cả các số tự nhiên $x$ thỏa mãn bằng $%d$' % sum_v,
         'Đúng. Tổng các số từ $%d$ đến $%d$ bằng $%d$.' % (valid[0], valid[-1], sum_v)),
        ('Tổng tất cả các số tự nhiên $x$ thỏa mãn bằng $%d$' % (sum_v + 12),
         'Sai. Tổng đúng bằng $%d$.' % sum_v)
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
