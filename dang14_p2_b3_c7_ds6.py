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

def bt_dang14_p2_b3_c7_ds6(self):
    # Dạng 14: Làm tròn giá trị biểu thức hỗn hợp nhiều phép tính số thập phân
    x_v = Decimal('%d.%d' % (randint(3, 8), randint(2, 8)))
    y_v = Decimal('%d.%d' % (randint(2, 7), randint(1, 9)))
    k_v = Decimal('%d.%d' % (randint(1, 3), randint(2, 8)))
    m_v = random.choice([Decimal('0.3'), Decimal('0.6'), Decimal('0.7'), Decimal('0.9')])
    z_num = randint(12, 35)
    z_v = Decimal(z_num) / Decimal('10')
    while (z_v * Decimal('10')) % (m_v * Decimal('10')) == 0:
        z_v += Decimal('0.1')

    part1 = (x_v + y_v) * k_v
    part2 = z_v / m_v
    val_A = part1 - part2
    r_p2_2 = _round_dec(part2, '0.01')
    r_A_1 = _round_dec(val_A, '0.1')
    r_A_0 = _round_dec(val_A, '1')

    est_A = (_round_dec(x_v, '1') + _round_dec(y_v, '1')) * _round_dec(k_v, '1') - _round_dec(z_v, '1') / Decimal('1')

    sx, sy, sk, sz, sm = _fmt_dec_exact(x_v), _fmt_dec_exact(y_v), _fmt_dec_exact(k_v), _fmt_dec_exact(z_v), _fmt_dec_exact(m_v)
    noidungcauhoi = ('Cho biểu thức $B = (%s + %s) \\cdot %s - %s : %s$. Xét tính đúng, sai của các khẳng định sau:' % (sx, sy, sk, sz, sm))

    p1 = [
        ('\\True Giá trị của phép tính $(%s + %s) \\cdot %s$ đúng bằng $%s$' % (sx, sy, sk, _fmt_dec_exact(part1)),
         'Đúng. Ta có $(%s + %s) \\cdot %s = %s \\cdot %s = %s$.' % (sx, sy, sk, _fmt_dec_exact(x_v + y_v), sk, _fmt_dec_exact(part1))),
        ('Giá trị của phép tính $(%s + %s) \\cdot %s$ bằng $%s$' % (sx, sy, sk, _fmt_dec_exact(part1 + Decimal('1.5'))),
         'Sai. Thực hiện trong ngoặc trước: $(%s + %s) \\cdot %s = %s \\cdot %s = %s$.' % (sx, sy, sk, _fmt_dec_exact(x_v + y_v), sk, _fmt_dec_exact(part1)))
    ]
    p2 = [
        ('\\True Thương $%s : %s$ làm tròn đến hàng phần trăm được $%s$' % (sz, sm, _fmt_dec_fixed(r_p2_2, 2)),
         'Đúng. Ta có $%s : %s = %s\\ldots$, làm tròn đến hàng phần trăm được $%s$.' % (sz, sm, _fmt_dec_fixed(part2, 4), _fmt_dec_fixed(r_p2_2, 2))),
        ('Thương $%s : %s$ làm tròn đến hàng phần trăm được $%s$' % (sz, sm, _fmt_dec_fixed(r_p2_2 + Decimal('0.03'), 2)),
         'Sai. Thương $%s : %s = %s\\ldots$ làm tròn đến hàng phần trăm là $%s$.' % (sz, sm, _fmt_dec_fixed(part2, 4), _fmt_dec_fixed(r_p2_2, 2)))
    ]
    p3 = [
        ('\\True Giá trị của $B$ làm tròn đến hàng phần mười bằng $%s$' % _fmt_dec_fixed(r_A_1, 1),
         'Đúng. Ta có $B = %s - %s\\ldots = %s\\ldots$, làm tròn đến hàng phần mười được $%s$.' % (_fmt_dec_exact(part1), _fmt_dec_fixed(part2, 4), _fmt_dec_fixed(val_A, 4), _fmt_dec_fixed(r_A_1, 1))),
        ('Giá trị của $B$ làm tròn đến hàng phần mười bằng $%s$' % _fmt_dec_fixed(r_A_1 + Decimal('0.3'), 1),
         'Sai. Giá trị đúng của $B$ là $%s\\ldots$, làm tròn đến hàng phần mười phải được $%s$.' % (_fmt_dec_fixed(val_A, 4), _fmt_dec_fixed(r_A_1, 1)))
    ]
    p4 = [
        ('\\True Làm tròn giá trị của $B$ đến hàng đơn vị ta được $%s$' % _fmt_dec_fixed(r_A_0, 0),
         'Đúng. Vì $B = %s\\ldots$ nên làm tròn đến hàng đơn vị được $%s$.' % (_fmt_dec_fixed(val_A, 4), _fmt_dec_fixed(r_A_0, 0))),
        ('Giá trị của $B$ là một số nhỏ hơn $0$' if val_A > 0 else 'Giá trị của $B$ là một số lớn hơn $0$',
         'Sai. Giá trị $B = %s\\ldots$ là số %s.' % (_fmt_dec_fixed(val_A, 4), 'dương' if val_A > 0 else 'âm'))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
