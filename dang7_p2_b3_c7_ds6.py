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

def bt_dang7_p2_b3_c7_ds6(self):
    # Dạng 7: Ước lượng và tính toán làm tròn tích và thương các số thập phân
    a = Decimal('%d.%d%d' % (randint(3, 8), randint(1, 4), randint(2, 8)))
    b = Decimal('%d.%d%d' % (randint(2, 6), randint(6, 9), randint(1, 8)))
    # For division c : d with terminating or repeating decimal, pick d in [3, 6, 7, 9]
    d = random.choice([Decimal('3'), Decimal('6'), Decimal('7'), Decimal('9')])
    c_num = randint(25, 65)
    c = Decimal(c_num) + Decimal(random.choice(['0.2', '0.4', '0.5', '0.8']))
    while (c * Decimal('10')) % d == 0:
        c += Decimal('0.1')

    prod_exact = a * b
    prod_r1 = _round_dec(prod_exact, '0.1')
    ra, rb = _round_dec(a, '1'), _round_dec(b, '1')
    est_prod = ra * rb

    quot_exact = c / d
    quot_r2 = _round_dec(quot_exact, '0.01')

    sa, sb, sc, sd = _fmt_dec_fixed(a, 2), _fmt_dec_fixed(b, 2), _fmt_dec_fixed(c, 1), _fmt_dec_fixed(d, 0)
    noidungcauhoi = ('Cho tích $P = %s \\cdot %s$ và thương $Q = %s : %s$. Xét tính đúng, sai của các khẳng định sau:' % (sa, sb, sc, sd))

    p1 = [
        ('\\True Làm tròn các thừa số của $P$ đến hàng đơn vị thì ước lượng được $P \\approx %s$' % _fmt_dec_fixed(est_prod, 0),
         'Đúng. Ta có $%s \\approx %s$ và $%s \\approx %s$, nên $P \\approx %s \\cdot %s = %s$.' % (sa, _fmt_dec_fixed(ra, 0), sb, _fmt_dec_fixed(rb, 0), _fmt_dec_fixed(ra, 0), _fmt_dec_fixed(rb, 0), _fmt_dec_fixed(est_prod, 0))),
        ('Làm tròn các thừa số của $P$ đến hàng đơn vị thì ước lượng được $P \\approx %s$' % _fmt_dec_fixed(est_prod + ra, 0),
         'Sai. Làm tròn đến hàng đơn vị ta được $%s \\cdot %s = %s$.' % (_fmt_dec_fixed(ra, 0), _fmt_dec_fixed(rb, 0), _fmt_dec_fixed(est_prod, 0)))
    ]
    p2 = [
        ('\\True Tính giá trị chính xác của $P$ rồi làm tròn đến hàng phần mười ta được $%s$' % _fmt_dec_fixed(prod_r1, 1),
         'Đúng. Tích chính xác $P = %s$, làm tròn đến hàng phần mười được $%s$.' % (_fmt_dec_fixed(prod_exact, 4), _fmt_dec_fixed(prod_r1, 1))),
        ('Tính giá trị chính xác của $P$ rồi làm tròn đến hàng phần mười ta được $%s$' % _fmt_dec_fixed(prod_r1 + Decimal('0.2'), 1),
         'Sai. Tích $P = %s$ làm tròn đến hàng phần mười bằng $%s$.' % (_fmt_dec_fixed(prod_exact, 4), _fmt_dec_fixed(prod_r1, 1)))
    ]
    p3 = [
        ('\\True Làm tròn thương $Q$ đến hàng phần trăm ta được $%s$' % _fmt_dec_fixed(quot_r2, 2),
         'Đúng. Thực hiện phép chia $%s : %s = %s\\ldots$, làm tròn đến hàng phần trăm được $%s$.' % (sc, sd, _fmt_dec_fixed(quot_exact, 4), _fmt_dec_fixed(quot_r2, 2))),
        ('Làm tròn thương $Q$ đến hàng phần trăm ta được $%s$' % _fmt_dec_fixed(quot_r2 + Decimal('0.03'), 2),
         'Sai. Giá trị $%s : %s = %s\\ldots$ làm tròn đến hàng phần trăm phải là $%s$.' % (sc, sd, _fmt_dec_fixed(quot_exact, 4), _fmt_dec_fixed(quot_r2, 2)))
    ]
    if prod_r1 > quot_r2:
        p4 = [
            ('\\True Giá trị của $P$ lớn hơn giá trị của $Q$',
             'Đúng. Vì $P = %s > %s \\approx Q$.' % (_fmt_dec_fixed(prod_exact, 4), _fmt_dec_fixed(quot_r2, 2))),
            ('Tổng $P + Q$ sau khi làm tròn đến hàng đơn vị bằng $%s$' % _fmt_dec_fixed(_round_dec(prod_exact + quot_exact, '1') + Decimal('4'), 0),
             'Sai. Tổng $P + Q \\approx %s + %s = %s$, làm tròn đến hàng đơn vị bằng $%s$.' % (_fmt_dec_fixed(prod_r1, 1), _fmt_dec_fixed(quot_r2, 2), _fmt_dec_exact(_round_dec(prod_exact + quot_exact, '0.01')), _fmt_dec_fixed(_round_dec(prod_exact + quot_exact, '1'), 0)))
        ]
    else:
        p4 = [
            ('\\True Giá trị của $Q$ lớn hơn hoặc bằng giá trị của $P$',
             'Đúng. Vì $Q \\approx %s \\ge %s = P$.' % (_fmt_dec_fixed(quot_r2, 2), _fmt_dec_fixed(prod_exact, 4))),
            ('Giá trị của $P$ lớn hơn giá trị của $Q$',
             'Sai. Vì $P = %s < %s \\approx Q$.' % (_fmt_dec_fixed(prod_exact, 4), _fmt_dec_fixed(quot_r2, 2)))
        ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
