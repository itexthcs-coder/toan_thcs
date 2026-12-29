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

def bt_dang7_p2_b4_c7_ds6(self):
    # Dạng 7: Phân tích phương trình tìm x chứa tỉ số phần trăm
    p1_v = random.choice([15, 20, 25, 35, 45])
    p2_v = random.choice([15, 20, 25, 30, 40])
    sum_p = p1_v + p2_v
    x_ans = random.choice([40, 60, 80, 120, 140, 160, 200])
    b = Decimal(x_ans * sum_p) / Decimal(100)
    part1 = Decimal(x_ans * p1_v) / Decimal(100)
    part2 = Decimal(x_ans * p2_v) / Decimal(100)

    sb = _fmt_dec(b)
    noidungcauhoi = ('Cho số dương $x$ thỏa mãn đẳng thức: $%d\\%% \\cdot x + %d\\%% \\cdot x = %s$. Xét tính đúng, sai của các khẳng định sau:' % (p1_v, p2_v, sb))
    p1 = [
        ('\\True Vế trái của đẳng thức có thể viết gọn thành $%d\\%% \\cdot x$' % sum_p,
         'Đúng. Áp dụng tính chất phân phối: $(%d\\%% + %d\\%%) \\cdot x = %d\\%% \\cdot x$.' % (p1_v, p2_v, sum_p)),
        ('Vế trái của đẳng thức bằng $(%d \\cdot %d)\\%% \\cdot x$' % (p1_v, p2_v),
         'Sai. Phải cộng hai hệ số phần trăm: $(%d + %d)\\%% \\cdot x = %d\\%% \\cdot x$.' % (p1_v, p2_v, sum_p))
    ]
    p2 = [
        ('\\True Giá trị của $x$ tìm được bằng $%d$' % x_ans,
         'Đúng. $x = %s : \\dfrac{%d}{100} = %d$.' % (sb, sum_p, x_ans)),
        ('Giá trị của $x$ tìm được bằng $%s$' % _fmt_dec(b * Decimal(sum_p) / Decimal(100)),
         'Sai. Ta có $x = %s : \\dfrac{%d}{100} = %d$.' % (sb, sum_p, x_ans))
    ]
    p3 = [
        ('\\True Giá trị của $%d\\%% \\cdot x$ bằng $%s$' % (p1_v, _fmt_dec(part1)),
         'Đúng. $%d \\cdot \\dfrac{%d}{100} = %s$.' % (x_ans, p1_v, _fmt_dec(part1))),
        ('Giá trị của $%d\\%% \\cdot x$ bằng $%s$' % (p1_v, _fmt_dec(part1 + Decimal(10))),
         'Sai. $%d \\cdot \\dfrac{%d}{100} = %s$.' % (x_ans, p1_v, _fmt_dec(part1)))
    ]
    p4 = [
        ('\\True Số $x$ tìm được chia hết cho $20$',
         'Đúng. Vì $x = %d$ chia hết cho $20$.' % x_ans),
        ('Tổng hai số $x$ và $%s$ nhỏ hơn $%d$' % (sb, x_ans),
         'Sai. Vì $%d + %s = %s > %d$.' % (x_ans, sb, _fmt_dec(Decimal(x_ans) + b), x_ans))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
