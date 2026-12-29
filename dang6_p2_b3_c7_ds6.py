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

def bt_dang6_p2_b3_c7_ds6(self):
    # Dạng 6: Ước lượng và tính chính xác tổng, hiệu các số thập phân
    a = Decimal('%d.%d%d' % (randint(120, 290), randint(1, 4), randint(2, 8)))
    b = Decimal('%d.%d%d' % (randint(50, 95), randint(6, 9), randint(1, 8)))
    c = Decimal('%d.%d%d' % (randint(25, 45), randint(6, 9), randint(1, 8)))
    expr_exact = a + b - c
    expr_round1 = _round_dec(expr_exact, '0.1')
    ra, rb, rc = _round_dec(a, '1'), _round_dec(b, '1'), _round_dec(c, '1')
    est_unit = ra + rb - rc
    ra10, rb10, rc10 = _round_dec(a, '1E+1'), _round_dec(b, '1E+1'), _round_dec(c, '1E+1')
    est_ten = ra10 + rb10 - rc10
    diff_est = abs(expr_exact - est_unit)

    sa, sb, sc = _fmt_dec_fixed(a, 2), _fmt_dec_fixed(b, 2), _fmt_dec_fixed(c, 2)
    noidungcauhoi = ('Cho biểu thức $A = %s + %s - %s$. Xét tính đúng, sai của các khẳng định sau:' % (sa, sb, sc))

    p1 = [
        ('\\True Khi làm tròn từng số trong biểu thức $A$ đến hàng đơn vị, giá trị ước lượng của $A$ là $%s$' % _fmt_dec_fixed(est_unit, 0),
         'Đúng. Ta làm tròn $%s \\approx %s$, $%s \\approx %s$, $%s \\approx %s$, suy ra $A \\approx %s + %s - %s = %s$.' % (sa, _fmt_dec_fixed(ra, 0), sb, _fmt_dec_fixed(rb, 0), sc, _fmt_dec_fixed(rc, 0), _fmt_dec_fixed(ra, 0), _fmt_dec_fixed(rb, 0), _fmt_dec_fixed(rc, 0), _fmt_dec_fixed(est_unit, 0))),
        ('Khi làm tròn từng số trong biểu thức $A$ đến hàng đơn vị, giá trị ước lượng của $A$ là $%s$' % _fmt_dec_fixed(est_unit + Decimal('3'), 0),
         'Sai. Làm tròn từng số đến hàng đơn vị ta được $%s + %s - %s = %s$.' % (_fmt_dec_fixed(ra, 0), _fmt_dec_fixed(rb, 0), _fmt_dec_fixed(rc, 0), _fmt_dec_fixed(est_unit, 0)))
    ]
    p2 = [
        ('\\True Giá trị chính xác của biểu thức $A$ bằng $%s$' % _fmt_dec_fixed(expr_exact, 2),
         'Đúng. Ta tính lần lượt $%s + %s = %s$, rồi $%s - %s = %s$.' % (sa, sb, _fmt_dec_fixed(a + b, 2), _fmt_dec_fixed(a + b, 2), sc, _fmt_dec_fixed(expr_exact, 2))),
        ('Giá trị chính xác của biểu thức $A$ bằng $%s$' % _fmt_dec_fixed(expr_exact + Decimal('1.10'), 2),
         'Sai. Kết quả tính chính xác của $A$ là $%s$.' % _fmt_dec_fixed(expr_exact, 2))
    ]
    p3 = [
        ('\\True Làm tròn giá trị chính xác của $A$ đến hàng phần mười ta được $%s$' % _fmt_dec_fixed(expr_round1, 1),
         'Đúng. Làm tròn $%s$ đến hàng phần mười được $%s$.' % (_fmt_dec_fixed(expr_exact, 2), _fmt_dec_fixed(expr_round1, 1))),
        ('Khi làm tròn từng số đến hàng chục, giá trị ước lượng của $A$ là $%s$' % _fmt_dec_fixed(est_ten + Decimal('20'), 0),
         'Sai. Làm tròn đến hàng chục: $%s + %s - %s = %s$.' % (_fmt_dec_fixed(ra10, 0), _fmt_dec_fixed(rb10, 0), _fmt_dec_fixed(rc10, 0), _fmt_dec_fixed(est_ten, 0)))
    ]
    p4 = [
        ('\\True Độ lệch giữa giá trị chính xác của $A$ và giá trị ước lượng bằng cách làm tròn đến hàng đơn vị nhỏ hơn $2$',
         'Đúng. Độ lệch bằng $|%s - %s| = %s < 2$.' % (_fmt_dec_fixed(expr_exact, 2), _fmt_dec_fixed(est_unit, 0), _fmt_dec_exact(diff_est))),
        ('Giá trị ước lượng $%s$ (làm tròn đến hàng đơn vị) trùng khít với kết quả làm tròn $A$ đến hàng đơn vị' % _fmt_dec_fixed(est_unit, 0)
         if est_unit != _round_dec(expr_exact, '1')
         else 'Giá trị ước lượng khi làm tròn từng số đến hàng chục luôn bằng giá trị ước lượng khi làm tròn đến hàng đơn vị',
         'Sai. Giá trị chính xác là $%s$ làm tròn đến hàng đơn vị là $%s$; ngoài ra ước lượng hàng chục là $%s$ và hàng đơn vị là $%s$.' % (_fmt_dec_fixed(expr_exact, 2), _fmt_dec_fixed(_round_dec(expr_exact, '1'), 0), _fmt_dec_fixed(est_ten, 0), _fmt_dec_fixed(est_unit, 0)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
