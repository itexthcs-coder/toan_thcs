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

def bt_dang12_p2_b3_c7_ds6(self):
    # Dạng 12: Phân tích sai lệch (sai số) khi làm tròn một số thập phân đến các hàng khác nhau
    ip = randint(5, 39)
    d1 = random.choice([2, 3, 6, 7])
    d2 = random.choice([1, 2, 3, 4, 6, 7, 8, 9])
    d3 = random.choice([1, 3, 5, 7, 9])
    x_val = Decimal('%d.%d%d%d' % (ip, d1, d2, d3))
    r_unit = _round_dec(x_val, '1')
    r_tenth = _round_dec(x_val, '0.1')
    err_unit = abs(x_val - r_unit)
    err_tenth = abs(x_val - r_tenth)

    sx = _fmt_dec_fixed(x_val, 3)
    su = _fmt_dec_fixed(r_unit, 0)
    st = _fmt_dec_fixed(r_tenth, 1)
    seu = _fmt_dec_exact(err_unit)
    set_ = _fmt_dec_exact(err_tenth)

    noidungcauhoi = ('Cho số thập phân $x = %s$. Gọi $x_1$ là số thu được khi làm tròn $x$ đến hàng đơn vị và $x_2$ là số thu được khi làm tròn $x$ đến hàng phần mười. Xét tính đúng, sai của các khẳng định sau:' % sx)
    p1 = [
        ('\\True Độ lệch $|x - x_1|$ bằng $%s$' % seu,
         'Đúng. Ta có $x_1 = %s$ nên $|x - x_1| = |%s - %s| = %s$.' % (su, sx, su, seu)),
        ('Độ lệch $|x - x_1|$ bằng $%s$' % _fmt_dec_exact(err_unit + Decimal('0.1')),
         'Sai. Với $x_1 = %s$, độ lệch đúng là $|%s - %s| = %s$.' % (su, sx, su, seu))
    ]
    p2 = [
        ('\\True Độ lệch $|x - x_2|$ bằng $%s$' % set_,
         'Đúng. Ta có $x_2 = %s$ nên $|x - x_2| = |%s - %s| = %s$.' % (st, sx, st, set_)),
        ('Độ lệch $|x - x_2|$ lớn hơn $0,05$',
         'Sai. Khi làm tròn đến hàng phần mười, độ lệch $|x - x_2| = %s \\le 0,05$.' % set_)
    ]
    p3 = [
        ('\\True Làm tròn đến hàng phần mười cho sai lệch nhỏ hơn làm tròn đến hàng đơn vị, tức là $|x - x_2| < |x - x_1|$',
         'Đúng. Vì $%s < %s$ nên $|x - x_2| < |x - x_1|$.' % (set_, seu)),
        ('Độ lệch $|x - x_1|$ nhỏ hơn độ lệch $|x - x_2|$',
         'Sai. Ta có $|x - x_1| = %s > %s = |x - x_2|$.' % (seu, set_))
    ]
    is_x1_bigger = (r_unit > x_val)
    p4 = [
        ('\\True Tổng $x_1 + x_2$ bằng $%s$' % _fmt_dec_fixed(r_unit + r_tenth, 1),
         'Đúng. Ta có $x_1 + x_2 = %s + %s = %s$.' % (su, st, _fmt_dec_fixed(r_unit + r_tenth, 1))),
        ('Số $x_1$ nhỏ hơn $x$' if is_x1_bigger else 'Số $x_1$ lớn hơn $x$',
         'Sai. Vì $x_1 = %s$ và $x = %s$.' % (su, sx))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
