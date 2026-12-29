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

def bt_dang11_p2_b3_c7_ds6(self):
    # Dạng 11: Quy đổi hai phân số sang số thập phân và làm tròn đến nhiều hàng
    den1 = random.choice([3, 6, 7, 9, 11])
    num1 = randint(den1 + 1, 3 * den1 - 1)
    while math.gcd(num1, den1) != 1:
        num1 += 1
    den2 = random.choice([7, 11, 12, 15])
    while den2 == den1:
        den2 = random.choice([7, 11, 12, 15])
    num2 = randint(den2 + 1, 2 * den2 - 1)
    while math.gcd(num2, den2) != 1:
        num2 += 1

    val1 = Decimal(num1) / Decimal(den1)
    val2 = Decimal(num2) / Decimal(den2)
    sum_val = Decimal(num1 * den2 + num2 * den1) / Decimal(den1 * den2)

    r1_1 = _round_dec(val1, '0.1')
    r1_2 = _round_dec(val1, '0.01')
    r2_3 = _round_dec(val2, '0.001')
    rsum_2 = _round_dec(sum_val, '0.01')

    f1 = '\\dfrac{%d}{%d}' % (num1, den1)
    f2 = '\\dfrac{%d}{%d}' % (num2, den2)
    noidungcauhoi = ('Cho hai phân số $a = %s$ và $b = %s$. Xét tính đúng, sai của các khẳng định sau:' % (f1, f2))

    p1 = [
        ('\\True Viết phân số $a$ dưới dạng số thập phân rồi làm tròn đến hàng phần mười được $%s$' % _fmt_dec_fixed(r1_1, 1),
         'Đúng. Ta có $%s = %s\\ldots$, làm tròn đến hàng phần mười được $%s$.' % (f1, _fmt_dec_fixed(val1, 4), _fmt_dec_fixed(r1_1, 1))),
        ('Viết phân số $a$ dưới dạng số thập phân rồi làm tròn đến hàng phần mười được $%s$' % _fmt_dec_fixed(r1_1 + Decimal('0.2'), 1),
         'Sai. $%s = %s\\ldots$ làm tròn đến hàng phần mười phải được $%s$.' % (f1, _fmt_dec_fixed(val1, 4), _fmt_dec_fixed(r1_1, 1)))
    ]
    p2 = [
        ('\\True Làm tròn giá trị thập phân của $a$ đến hàng phần trăm được $%s$' % _fmt_dec_fixed(r1_2, 2),
         'Đúng. Vì $%s = %s\\ldots$ nên làm tròn đến hàng phần trăm được $%s$.' % (f1, _fmt_dec_fixed(val1, 4), _fmt_dec_fixed(r1_2, 2))),
        ('Làm tròn giá trị thập phân của $a$ đến hàng phần trăm được $%s$' % _fmt_dec_fixed(r1_2 + Decimal('0.02'), 2),
         'Sai. Kết quả đúng khi làm tròn đến hàng phần trăm của $a$ là $%s$.' % _fmt_dec_fixed(r1_2, 2))
    ]
    p3 = [
        ('\\True Viết phân số $b$ dưới dạng số thập phân rồi làm tròn đến hàng phần nghìn được $%s$' % _fmt_dec_fixed(r2_3, 3),
         'Đúng. Ta có $%s = %s\\ldots$, làm tròn đến hàng phần nghìn được $%s$.' % (f2, _fmt_dec_fixed(val2, 5), _fmt_dec_fixed(r2_3, 3))),
        ('Viết phân số $b$ dưới dạng số thập phân rồi làm tròn đến hàng phần nghìn được $%s$' % _fmt_dec_fixed(r2_3 - Decimal('0.002'), 3),
         'Sai. Vì $%s = %s\\ldots$ nên làm tròn đến hàng phần nghìn phải được $%s$.' % (f2, _fmt_dec_fixed(val2, 5), _fmt_dec_fixed(r2_3, 3)))
    ]
    p4 = [
        ('\\True Tổng $a + b$ làm tròn đến hàng phần trăm cho kết quả bằng $%s$' % _fmt_dec_fixed(rsum_2, 2),
         'Đúng. Ta có $a + b = %s + %s = \\dfrac{%d}{%d} = %s\\ldots$, làm tròn đến hàng phần trăm được $%s$.' % (f1, f2, num1 * den2 + num2 * den1, den1 * den2, _fmt_dec_fixed(sum_val, 4), _fmt_dec_fixed(rsum_2, 2))),
        ('Tổng $a + b$ làm tròn đến hàng phần trăm cho kết quả bằng $%s$' % _fmt_dec_fixed(rsum_2 + Decimal('0.05'), 2),
         'Sai. Tổng $a + b = \\dfrac{%d}{%d} = %s\\ldots$ làm tròn đến hàng phần trăm được $%s$.' % (num1 * den2 + num2 * den1, den1 * den2, _fmt_dec_fixed(sum_val, 4), _fmt_dec_fixed(rsum_2, 2)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
