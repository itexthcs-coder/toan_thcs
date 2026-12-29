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

def bt_dang6_p2_b4_c7_ds6(self):
    # Dạng 6: Tăng m% rồi lại giảm m% của cùng một số (Vận dụng)
    A = Decimal(random.choice([200, 300, 400, 500, 600, 800]))
    m = Decimal(random.choice([10, 20, 25, 30]))
    B = A + (A * m) / Decimal(100)
    C = B - (B * m) / Decimal(100)
    net_loss = A - C
    net_pct = (net_loss * Decimal(100)) / A

    sA, sm, sB, sC = _fmt_dec(A), _fmt_dec(m), _fmt_dec(B), _fmt_dec(C)
    noidungcauhoi = ('Cho số $A = %s$. Đầu tiên tăng số $A$ thêm $%s\\%%$ của nó để được số $B$, sau đó lại giảm số $B$ đi $%s\\%%$ của $B$ để được số $C$. Xét tính đúng, sai của các khẳng định sau:' % (sA, sm, sm))
    p1 = [
        ('\\True Số $B$ thu được sau bước thứ nhất bằng $%s$' % sB,
         'Đúng. $B = %s + %s \\cdot \\dfrac{%s}{100} = %s$.' % (sA, sA, sm, sB)),
        ('Số $B$ thu được sau bước thứ nhất bằng $%s$' % _fmt_dec(A + m),
         'Sai. Phải tăng thêm $%s\\%%$ của $%s$ là $%s$, nên $B = %s$.' % (sm, sA, _fmt_dec(B - A), sB))
    ]
    p2 = [
        ('\\True Số $C$ thu được sau bước thứ hai bằng $%s$' % sC,
         'Đúng. Giảm $%s\\%%$ của $B$: $C = %s - %s \\cdot \\dfrac{%s}{100} = %s$.' % (sm, sB, sB, sm, sC)),
        ('Số $C$ thu được sau bước thứ hai đúng bằng số $A$ ban đầu',
         'Sai. Giá trị $C = %s < %s = A$.' % (sC, sA))
    ]
    p3 = [
        ('\\True Số $C$ nhỏ hơn số $A$ ban đầu một lượng bằng $%s$' % _fmt_dec(net_loss),
         'Đúng. $A - C = %s - %s = %s$.' % (sA, sC, _fmt_dec(net_loss))),
        ('Số $C$ lớn hơn số $A$ ban đầu',
         'Sai. Ta tính được $C = %s < %s = A$.' % (sC, sA))
    ]
    p4 = [
        ('\\True So với số $A$ ban đầu, số $C$ đã giảm $%s\\%%$' % _fmt_dec(net_pct),
         'Đúng. Tỉ số phần trăm giảm là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (_fmt_dec(net_loss), sA, _fmt_dec(net_pct))),
        ('Tỉ số phần trăm giữa $C$ và $A$ bằng $100\\%$',
         'Sai. Tỉ số phần trăm của $C$ và $A$ là $%s\\%%$.' % _fmt_dec(Decimal(100) - net_pct))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
