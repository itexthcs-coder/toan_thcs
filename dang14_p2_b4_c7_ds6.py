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

def bt_dang14_p2_b4_c7_ds6(self):
    # Dạng 14: Hình chữ nhật thay đổi kích thước theo phần trăm và tỉ số phần trăm diện tích (TikZ cố định tọa độ)
    a = Decimal(random.choice([10, 12, 15, 20]))
    b = Decimal(random.choice([6, 8, 10]))
    p_inc = Decimal(random.choice([10, 20, 25]))
    q_dec = Decimal(random.choice([10, 20]))

    a_new = a + (a * p_inc) / Decimal(100)
    b_new = b - (b * q_dec) / Decimal(100)
    S_old = a * b
    S_new = a_new * b_new
    diff_S = S_new - S_old
    pct_S = (diff_S * Decimal(100)) / S_old
    while diff_S == 0:
        p_inc += Decimal(10)
        a_new = a + (a * p_inc) / Decimal(100)
        S_new = a_new * b_new
        diff_S = S_new - S_old
        pct_S = (diff_S * Decimal(100)) / S_old

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (4.5,2.4);\n'
        '\\node[below=3pt] at (2.25,0) {$a = %s$};\n'
        '\\node[left=3pt] at (0,1.2) {$b = %s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (_fmt_dec(a), _fmt_dec(b))

    noidungcauhoi = ('Cho một hình chữ nhật ban đầu có chiều dài $a = %s$ và chiều rộng $b = %s$ (như hình vẽ). Khi tăng chiều dài thêm $%s\\%%$ và giảm chiều rộng đi $%s\\%%$, ta thu được hình chữ nhật mới. Xét tính đúng, sai của các khẳng định sau:\n%s' % (
        _fmt_dec(a), _fmt_dec(b), _fmt_dec(p_inc), _fmt_dec(q_dec), tikz))

    p1 = [
        ('\\True Chiều dài mới là $%s$ và chiều rộng mới là $%s$' % (_fmt_dec(a_new), _fmt_dec(b_new)),
         'Đúng. Chiều dài mới là $%s \\cdot \\dfrac{%s}{100} = %s$; chiều rộng mới là $%s \\cdot \\dfrac{%s}{100} = %s$.' % (
             _fmt_dec(a), _fmt_dec(100 + p_inc), _fmt_dec(a_new), _fmt_dec(b), _fmt_dec(100 - q_dec), _fmt_dec(b_new))),
        ('Chiều dài mới là $%s$ và chiều rộng mới là $%s$' % (_fmt_dec(a + p_inc), _fmt_dec(b_new)),
         'Sai. Chiều dài mới phải tăng thêm $%s\\%%$ của $%s$, được $%s$.' % (_fmt_dec(p_inc), _fmt_dec(a), _fmt_dec(a_new)))
    ]
    p2 = [
        ('\\True Diện tích hình chữ nhật mới bằng $%s$' % _fmt_dec(S_new),
         'Đúng. $S_{\\text{mới}} = %s \\cdot %s = %s$.' % (_fmt_dec(a_new), _fmt_dec(b_new), _fmt_dec(S_new))),
        ('Diện tích hình chữ nhật mới luôn đúng bằng diện tích ban đầu $%s$' % _fmt_dec(S_old),
         'Sai. $S_{\\text{cũ}} = %s$, còn $S_{\\text{mới}} = %s$.' % (_fmt_dec(S_old), _fmt_dec(S_new)))
    ]
    if diff_S > 0:
        p3 = [
            ('\\True So với ban đầu, diện tích hình chữ nhật mới tăng thêm $%s\\%%$' % _fmt_dec(pct_S),
             'Đúng. Phần tăng là $%s - %s = %s$, ứng với $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (_fmt_dec(S_new), _fmt_dec(S_old), _fmt_dec(diff_S), _fmt_dec(diff_S), _fmt_dec(S_old), _fmt_dec(pct_S))),
            ('So với ban đầu, diện tích hình chữ nhật mới tăng thêm $%s\\%%$' % _fmt_dec(p_inc - q_dec),
             'Sai. Diện tích mới tăng $%s\\%%$, không phải $(%s - %s)\\%%$.' % (_fmt_dec(pct_S), _fmt_dec(p_inc), _fmt_dec(q_dec)))
        ]
    else:
        p3 = [
            ('\\True So với ban đầu, diện tích hình chữ nhật mới giảm đi $%s\\%%$' % _fmt_dec(-pct_S),
             'Đúng. Phần giảm là $%s - %s = %s$, ứng với $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (_fmt_dec(S_old), _fmt_dec(S_new), _fmt_dec(-diff_S), _fmt_dec(-diff_S), _fmt_dec(S_old), _fmt_dec(-pct_S))),
            ('So với ban đầu, diện tích hình chữ nhật mới không thay đổi',
             'Sai. Diện tích đã giảm $%s\\%%$.' % _fmt_dec(-pct_S))
        ]
    p4 = [
        ('\\True Tỉ số phần trăm của diện tích mới và diện tích cũ bằng $%s\\%%$' % _fmt_dec((S_new * Decimal(100)) / S_old),
         'Đúng. $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (_fmt_dec(S_new), _fmt_dec(S_old), _fmt_dec((S_new * Decimal(100)) / S_old))),
        ('Tỉ số phần trăm của chiều dài mới và chiều dài cũ bằng $%s\\%%$' % _fmt_dec(p_inc),
         'Sai. Chiều dài mới bằng $(100 + %s)\\%% = %s\\%%$ chiều dài cũ.' % (_fmt_dec(p_inc), _fmt_dec(100 + p_inc)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
