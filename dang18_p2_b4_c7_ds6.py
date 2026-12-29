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

def bt_dang18_p2_b4_c7_ds6(self):
    # Dạng 18 (Thực tế): Xe chở quá tải trọng bao nhiêu phần trăm và phân tích mức chở (Ví dụ 2 Luyện tập chung B31)
    cap = Decimal(random.choice([8, 10, 12]))
    overload_pct = Decimal(random.choice([15, 20, 25, 30, 35]))
    over_mass = (cap * overload_pct) / Decimal(100)
    actual = cap + over_mass
    ratio_pct = Decimal(100) + overload_pct
    box_mass = Decimal(random.choice(['0.4', '0.5', '0.6']))
    boxes_remove = int(math.ceil(float(over_mass / box_mass)))

    scap, sact, sover, spct = _fmt_dec(cap), _fmt_dec(actual), _fmt_dec(over_mass), _fmt_dec(overload_pct)
    noidungcauhoi = ('Một xe tải có tải trọng cho phép tối đa là $%s$ tấn nhưng thực tế đang chở $%s$ tấn hàng hóa (mỗi kiện hàng trên xe nặng $%s$ tấn). Xét tính đúng, sai của các khẳng định sau:' % (scap, sact, _fmt_dec(box_mass)))
    p1 = [
        ('\\True Khối lượng hàng xe chở vượt quá tải trọng cho phép là $%s$ tấn' % sover,
         'Đúng. Khối lượng quá tải là $%s - %s = %s$ (tấn).' % (sact, scap, sover)),
        ('Khối lượng hàng xe chở vượt quá tải trọng cho phép là $%s$ tấn' % _fmt_dec(over_mass + Decimal('1.0')),
         'Sai. Khối lượng quá tải là $%s - %s = %s$ (tấn).' % (sact, scap, sover))
    ]
    p2 = [
        ('\\True Xe tải đó đang chở quá tải $%s\\%%$ so với tải trọng cho phép' % spct,
         'Đúng. Tỉ lệ quá tải của xe là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (sover, scap, spct)),
        ('Xe tải đó đang chở quá tải $%s\\%%$ so với tải trọng cho phép' % _fmt_dec(_round_dec((over_mass * Decimal(100)) / actual, '0.1')),
         'Sai. Phải chia phần quá tải cho tải trọng cho phép $%s$ tấn, kết quả đúng là $%s\\%%$.' % (scap, spct))
    ]
    p3 = [
        ('\\True Tổng khối lượng hàng hiện có trên xe bằng $%s\\%%$ tải trọng cho phép' % _fmt_dec(ratio_pct),
         'Đúng. $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (sact, scap, _fmt_dec(ratio_pct))),
        ('Tổng khối lượng hàng hiện có trên xe bằng $%s\\%%$ tải trọng cho phép' % spct,
         'Sai. $%s\\%%$ mới là phần vượt quá; tổng khối lượng hàng bằng $%s\\%%$ tải trọng cho phép.' % (spct, _fmt_dec(ratio_pct)))
    ]
    p4 = [
        ('\\True Cần hạ bớt ít nhất $%d$ kiện hàng để khối lượng hàng trên xe không vượt quá tải trọng cho phép' % boxes_remove,
         'Đúng. Ta có $%s : %s = %s$, nên cần hạ bớt ít nhất $%d$ kiện hàng (giảm ít nhất $%s$ tấn).' % (sover, _fmt_dec(box_mass), _fmt_dec(_round_dec(over_mass / box_mass, '0.01')), boxes_remove, _fmt_dec(Decimal(boxes_remove) * box_mass))),
        ('Chỉ cần hạ bớt $1$ kiện hàng là xe đã không còn vượt tải trọng cho phép',
         'Sai. Hạ $1$ kiện hàng chỉ giảm $%s$ tấn $< %s$ tấn đang vượt quá.' % (_fmt_dec(box_mass), sover))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
