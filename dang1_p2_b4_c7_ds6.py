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

def bt_dang1_p2_b4_c7_ds6(self):
    # Dạng 1: Phân tích tỉ số và tỉ số phần trăm của hai số nguyên dương và tổng của chúng
    while True:
        a = random.choice([12, 15, 18, 24, 27, 36])
        b = random.choice([20, 25, 30, 40, 45, 50, 60])
        if a != b and (a * 100) % b == 0 and (b * 100) % a == 0:
            break
    f_ab = Fraction(a, b)
    pct_ab = (a * 100) // b
    pct_ba = (b * 100) // a
    pct_a_sum = _round_dec(Decimal(a * 100) / Decimal(a + b), '0.1')

    noidungcauhoi = ('Cho hai số tự nhiên $a = %d$ và $b = %d$. Xét tính đúng, sai của các khẳng định sau:' % (a, b))
    p1 = [
        ('\\True Tỉ số của $a$ và $b$ viết dưới dạng phân số tối giản là $%s$' % _fmt_frac(f_ab),
         'Đúng. Tỉ số của $%d$ và $%d$ là $\\dfrac{%d}{%d} = %s$.' % (a, b, a, b, _fmt_frac(f_ab))),
        ('Tỉ số của $a$ và $b$ viết dưới dạng phân số tối giản là $%s$' % _fmt_frac(Fraction(b, a)),
         'Sai. $\\dfrac{%d}{%d} = %s$ là tỉ số của $b$ và $a$; tỉ số của $a$ và $b$ là $%s$.' % (b, a, _fmt_frac(Fraction(b, a)), _fmt_frac(f_ab)))
    ]
    p2 = [
        ('\\True Tỉ số phần trăm của $a$ và $b$ bằng $%d\\%%$' % pct_ab,
         'Đúng. Tỉ số phần trăm của $a$ và $b$ là $\\dfrac{%d}{%d} \\cdot 100\\%% = %d\\%%$.' % (a, b, pct_ab)),
        ('Tỉ số phần trăm của $a$ và $b$ bằng $%d\\%%$' % (pct_ab + 10),
         'Sai. Tỉ số phần trăm của $a$ và $b$ phải là $\\dfrac{%d}{%d} \\cdot 100\\%% = %d\\%%$.' % (a, b, pct_ab))
    ]
    p3 = [
        ('\\True Tỉ số phần trăm của $b$ và $a$ bằng $%d\\%%$' % pct_ba,
         'Đúng. Tỉ số phần trăm của $b$ và $a$ là $\\dfrac{%d}{%d} \\cdot 100\\%% = %d\\%%$.' % (b, a, pct_ba)),
        ('Tỉ số phần trăm của $b$ và $a$ bằng $%d\\%%$' % pct_ab,
         'Sai. Tỉ số phần trăm của $b$ và $a$ là $\\dfrac{%d}{%d} \\cdot 100\\%% = %d\\%% \\ne %d\\%%$.' % (b, a, pct_ba, pct_ab))
    ]
    p4 = [
        ('\\True Tỉ số phần trăm của $a$ so với tổng $(a + b)$ (làm tròn đến hàng phần mười) là $%s\\%%$' % _fmt_dec(pct_a_sum),
         'Đúng. Tổng $a + b = %d$, nên $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.' % (a + b, a, a + b, _fmt_dec(pct_a_sum))),
        ('Tỉ số phần trăm của $a$ so với tổng $(a + b)$ lớn hơn $50\\%$' if a < b else 'Tỉ số phần trăm của $a$ so với tổng $(a + b)$ nhỏ hơn $50\\%$',
         'Sai. Vì $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.' % (a, a + b, _fmt_dec(pct_a_sum)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
