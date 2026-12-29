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

def bt_dang15_p2_b4_c7_ds6(self):
    # Dạng 15: Đọc biểu đồ cột kép tỉ số phần trăm thành phần (TikZ cố định tọa độ)
    m_x = random.choice([30, 36, 45])
    m_y = random.choice([20, 24, 30])
    n_x = m_x + random.choice([9, 15, 18])
    n_y = random.choice([24, 30, 36])
    M_tot = m_x + m_y
    N_tot = n_x + n_y
    pct_mx = _round_dec(Decimal(m_x * 100) / Decimal(M_tot), '0.1')
    pct_inc_x = _round_dec(Decimal((n_x - m_x) * 100) / Decimal(m_x), '0.1')
    tot_all = M_tot + N_tot
    pct_M_all = _round_dec(Decimal(M_tot * 100) / Decimal(tot_all), '0.1')

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (6.6,0);\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,3.6);\n'
        '\\draw[line width=1pt] (0.8,0) rectangle (1.6,2.1);\n'
        '\\draw[line width=1pt] (1.6,0) rectangle (2.4,1.4);\n'
        '\\draw[line width=1pt] (4.0,0) rectangle (4.8,2.9);\n'
        '\\draw[line width=1pt] (4.8,0) rectangle (5.6,2.0);\n'
        '\\node[above] at (1.2,2.1) {$%d$};\n'
        '\\node[above] at (2.0,1.4) {$%d$};\n'
        '\\node[above] at (4.4,2.9) {$%d$};\n'
        '\\node[above] at (5.2,2.0) {$%d$};\n'
        '\\node[below] at (1.2,-0.05) {$X$};\n'
        '\\node[below] at (2.0,-0.05) {$Y$};\n'
        '\\node[below] at (4.4,-0.05) {$X$};\n'
        '\\node[below] at (5.2,-0.05) {$Y$};\n'
        '\\node[below] at (1.6,-0.55) {Nhóm $M$};\n'
        '\\node[below] at (4.8,-0.55) {Nhóm $N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (m_x, m_y, n_x, n_y)

    noidungcauhoi = ('Biểu đồ dưới đây biểu diễn hai thành phần $X$ (cột bên trái) và $Y$ (cột bên phải) trong mỗi nhóm $M$ và $N$. Xét tính đúng, sai của các khẳng định sau:\n%s' % tikz)
    p1 = [
        ('\\True Tổng giá trị của nhóm $M$ bằng $%d$ và của nhóm $N$ bằng $%d$' % (M_tot, N_tot),
         'Đúng. Nhóm $M$ có tổng $%d + %d = %d$, nhóm $N$ có tổng $%d + %d = %d$.' % (m_x, m_y, M_tot, n_x, n_y, N_tot)),
        ('Tổng giá trị của nhóm $M$ lớn hơn tổng giá trị của nhóm $N$',
         'Sai. Tổng nhóm $M$ là $%d < %d$ của nhóm $N$.' % (M_tot, N_tot))
    ]
    p2 = [
        ('\\True Trong nhóm $M$, thành phần $X$ chiếm $%s\\%%$ tổng giá trị của nhóm (làm tròn đến hàng phần mười)' % _fmt_dec(pct_mx),
         'Đúng. Tỉ số phần trăm của $X$ trong nhóm $M$ là $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.' % (m_x, M_tot, _fmt_dec(pct_mx))),
        ('Trong nhóm $M$, thành phần $X$ chiếm dưới $40\\%$ tổng giá trị của nhóm',
         'Sai. Thành phần $X$ chiếm $%s\\%% > 40\\%%$.' % _fmt_dec(pct_mx))
    ]
    p3 = [
        ('\\True Thành phần $X$ ở nhóm $N$ tăng $%s\\%%$ so với thành phần $X$ ở nhóm $M$ (làm tròn đến hàng phần mười)' % _fmt_dec(pct_inc_x),
         'Đúng. Lượng tăng là $%d - %d = %d$, ứng với $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.' % (n_x, m_x, n_x - m_x, n_x - m_x, m_x, _fmt_dec(pct_inc_x))),
        ('Thành phần $X$ ở nhóm $N$ tăng $%d\\%%$ so với nhóm $M$' % (n_x - m_x),
         'Sai. Phải chia cho $%d$ rồi nhân $100\\%%$, kết quả khoảng $%s\\%%$.' % (m_x, _fmt_dec(pct_inc_x)))
    ]
    p4 = [
        ('\\True Tổng của nhóm $M$ chiếm khoảng $%s\\%%$ tổng giá trị cả hai nhóm $M$ và $N$ (làm tròn đến hàng phần mười)' % _fmt_dec(pct_M_all),
         'Đúng. Tổng hai nhóm là $%d + %d = %d$, nên nhóm $M$ chiếm $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.' % (M_tot, N_tot, tot_all, M_tot, tot_all, _fmt_dec(pct_M_all))),
        ('Tỉ số của thành phần $Y$ ở nhóm $M$ và ở nhóm $N$ bằng $1$',
         'Sai. Tỉ số đó là $\\dfrac{%d}{%d} = %s$.' % (m_y, n_y, _fmt_frac(Fraction(m_y, n_y))))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
