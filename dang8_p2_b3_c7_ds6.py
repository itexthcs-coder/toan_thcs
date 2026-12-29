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


def _fmt_int_sep(n):
    s = str(abs(int(n)))
    if len(s) >= 4:
        parts = []
        while s:
            parts.append(s[-3:])
            s = s[:-3]
        out = '\\,'.join(reversed(parts))
    else:
        out = s
    if n < 0:
        return '-' + out
    return out


def _fmt_dec_exact(val):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    if '.' in s:
        ip, fp = s.split('.')
        return _fmt_int_sep(int(ip)) + ',' + fp if not ip.startswith('-') else '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(s))


def _fmt_dec_fixed(val, places):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    if places <= 0:
        return _fmt_int_sep(int(d))
    s = format(d, '.%df' % places)
    ip, fp = s.split('.')
    if ip == '-0' and Decimal(s) == 0:
        ip = '0'
    if ip.startswith('-'):
        return '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(ip)) + ',' + fp


def _round_dec(d, q_str):
    q = Decimal(q_str)
    res = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if d < 0 and res != 0:
        res = -res
    return res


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

def bt_dang8_p2_b3_c7_ds6(self):
    # Dạng 8: Khoảng giá trị của số thập phân có 2 chữ số phần thập phân khi làm tròn đến hàng phần mười
    ip = randint(2, 18)
    d1 = randint(1, 8)
    k = Decimal('%d.%d' % (ip, d1))
    xmin = k - Decimal('0.05')
    xmax = k + Decimal('0.04')
    sum_mm = xmin + xmax
    # Test value out of range vs in range
    x_in = k - Decimal('0.02')
    x_out = k + Decimal('0.05')

    sk = _fmt_dec_fixed(k, 1)
    smin = _fmt_dec_fixed(xmin, 2)
    smax = _fmt_dec_fixed(xmax, 2)
    ssum = _fmt_dec_fixed(sum_mm, 2)
    sin = _fmt_dec_fixed(x_in, 2)
    sout = _fmt_dec_fixed(x_out, 2)

    noidungcauhoi = ('Biết $x$ là một số thập phân có đúng hai chữ số ở phần thập phân và khi làm tròn $x$ đến hàng phần mười ta được kết quả là $%s$. Xét tính đúng, sai của các khẳng định sau:' % sk)
    p1 = [
        ('\\True Giá trị nhỏ nhất có thể của $x$ là $%s$' % smin,
         'Đúng. Số có hai chữ số phần thập phân nhỏ nhất làm tròn đến hàng phần mười thành $%s$ là $%s$ (vì chữ số hàng phần trăm là $5$ được làm tròn lên).' % (sk, smin)),
        ('Giá trị nhỏ nhất có thể của $x$ là $%s$' % _fmt_dec_fixed(k - Decimal('0.04'), 2),
         'Sai. Số $%s$ khi làm tròn đến hàng phần mười cũng bằng $%s$ và nhỏ hơn $%s$.' % (smin, sk, _fmt_dec_fixed(k - Decimal('0.04'), 2)))
    ]
    p2 = [
        ('\\True Giá trị lớn nhất có thể của $x$ là $%s$' % smax,
         'Đúng. Nếu $x = %s$ thì chữ số hàng phần trăm là $5$ sẽ làm tròn lên $%s$; do đó giá trị lớn nhất của $x$ là $%s$.' % (sout, _fmt_dec_fixed(k + Decimal('0.1'), 1), smax)),
        ('Giá trị lớn nhất có thể của $x$ là $%s$' % sout,
         'Sai. Số $%s$ làm tròn đến hàng phần mười cho kết quả là $%s$, không phải $%s$.' % (sout, _fmt_dec_fixed(k + Decimal('0.1'), 1), sk))
    ]
    p3 = [
        ('\\True Có tất cả $10$ số thập phân $x$ thỏa mãn điều kiện của bài toán',
         'Đúng. Từ $%s$ đến $%s$ với bước nhảy $0,01$ có tất cả $10$ số.' % (smin, smax)),
        ('Có tất cả $9$ số thập phân $x$ thỏa mãn điều kiện của bài toán',
         'Sai. Kể cả $%s$, từ $%s$ đến $%s$ có tất cả $10$ số.' % (smin, smin, smax))
    ]
    p4 = [
        ('\\True Tổng của giá trị nhỏ nhất và giá trị lớn nhất của $x$ bằng $%s$' % ssum,
         'Đúng. Ta có $%s + %s = %s$.' % (smin, smax, ssum)),
        ('Số $%s$ có thể là một giá trị của $x$ thỏa mãn đề bài' % sout,
         'Sai. Khi làm tròn $%s$ đến hàng phần mười ta được $%s \\ne %s$; một giá trị thỏa mãn chẳng hạn là $%s$.' % (sout, _fmt_dec_fixed(k + Decimal('0.1'), 1), sk, sin))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
