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

def bt_dang3_p2_b3_c7_ds6(self):
    # Dạng 3: Quy ước giữ chữ số 0 tận cùng sau dấu phẩy khi làm tròn (Ví dụ 1a và câu hỏi mở rộng B30)
    ip = randint(12, 48)
    d3 = randint(1, 4)
    # Construct ip.037 style or ip.997 style
    if random.choice([True, False]):
        d1, d2 = 0, randint(1, 4)
        d3 = randint(5, 9)
        x_val = Decimal('%d.0%d%d' % (ip, d2, d3))
        r_tenth = _round_dec(x_val, '0.1')       # ip.0
        r_hund = _round_dec(x_val, '0.01')       # ip.0(d2+1)
        s_tenth_full = _fmt_dec_fixed(r_tenth, 1)
        s_tenth_short = _fmt_dec_fixed(Decimal(ip), 0)
        case_zero = True
    else:
        d3 = randint(6, 9)
        x_val = Decimal('%d.99%d' % (ip, d3))
        r_tenth = _round_dec(x_val, '0.1')       # (ip+1).0
        r_hund = _round_dec(x_val, '0.01')       # (ip+1).00
        s_tenth_full = _fmt_dec_fixed(r_tenth, 1)
        s_tenth_short = _fmt_dec_fixed(Decimal(ip + 1), 0)
        case_zero = False

    sx = _fmt_dec_fixed(x_val, 3)
    s_hund = _fmt_dec_fixed(r_hund, 2)
    diff_tenth = abs(x_val - r_tenth)
    s_diff = _fmt_dec_exact(diff_tenth)

    noidungcauhoi = ('Cho số thập phân $x = %s$. Xét tính đúng, sai của các khẳng định sau:' % sx)
    p1 = [
        ('\\True Khi làm tròn số $x$ đến hàng phần mười, kết quả cần viết là $%s$ để thể hiện độ chính xác đến hàng phần mười' % s_tenth_full,
         'Đúng. Làm tròn $x$ đến hàng phần mười được $%s$; ta giữ chữ số $0$ ở hàng phần mười để phân biệt với làm tròn đến hàng đơn vị ($%s$).' % (s_tenth_full, s_tenth_short)),
        ('Khi làm tròn số $x$ đến hàng phần mười, ta chỉ được viết kết quả là $%s$, viết $%s$ là sai' % (s_tenth_short, s_tenth_full),
         'Sai. Khi làm tròn đến hàng phần mười, kết quả viết là $%s$ để biểu thị rõ hàng làm tròn.' % s_tenth_full)
    ]
    if case_zero:
        p2 = [
            ('\\True Làm tròn số $x$ đến hàng phần trăm ta được $%s$' % s_hund,
             'Đúng. Chữ số hàng phần nghìn là $%s \\ge 5$ nên tăng chữ số hàng phần trăm ($%s$) thêm $1$, được $%s$.' % (d3, d2, s_hund)),
            ('Làm tròn số $x$ đến hàng phần trăm ta được $%s$' % _fmt_dec_fixed(Decimal('%d.0%d' % (ip, d2)), 2),
             'Sai. Chữ số hàng phần nghìn là $%s \\ge 5$ nên phải tăng chữ số hàng phần trăm lên $1$, được $%s$.' % (d3, s_hund))
        ]
    else:
        p2 = [
            ('\\True Làm tròn số $x$ đến hàng phần trăm ta được $%s$' % s_hund,
             'Đúng. Chữ số hàng phần nghìn là $%s \\ge 5$ nên tăng chữ số hàng phần trăm lên $1$ (nhớ sang các hàng trước), được $%s$.' % (d3, s_hund)),
            ('Làm tròn số $x$ đến hàng phần trăm ta được $%s,99$' % ip,
             'Sai. Vì chữ số hàng phần nghìn là $%s \\ge 5$ nên làm tròn đến hàng phần trăm phải được $%s$.' % (d3, s_hund))
        ]
    r_unit = _round_dec(x_val, '1')
    p3 = [
        ('\\True Làm tròn số $x$ đến hàng đơn vị ta được $%s$' % _fmt_dec_fixed(r_unit, 0),
         'Đúng. Làm tròn $x = %s$ đến hàng đơn vị ta được $%s$.' % (sx, _fmt_dec_fixed(r_unit, 0))),
        ('Làm tròn số $x$ đến hàng đơn vị ta được $%s$' % _fmt_dec_fixed(r_unit + (Decimal('1') if case_zero else Decimal('-1')), 0),
         'Sai. Chữ số hàng phần mười là $%s$ nên làm tròn đến hàng đơn vị phải được $%s$.' % ('0' if case_zero else '9', _fmt_dec_fixed(r_unit, 0)))
    ]
    p4 = [
        ('\\True Hiệu giữa số $x$ và giá trị làm tròn đến hàng phần mười (theo giá trị tuyệt đối) bằng $%s$' % s_diff,
         'Đúng. Ta có $|%s - %s| = %s$.' % (sx, s_tenth_full, s_diff)),
        ('Giá trị của $x$ sau khi làm tròn đến hàng phần mười thay đổi một lượng lớn hơn $0,1$',
         'Sai. Độ chênh lệch là $|%s - %s| = %s < 0,05 < 0,1$.' % (sx, s_tenth_full, s_diff))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
