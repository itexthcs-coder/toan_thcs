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

def bt_dang20_p2_b3_c7_ds6(self):
    # Dạng 20 (Thực tế): Chuyển động ô tô - vận tốc trung bình và ước lượng thời gian trên quãng đường mới
    s_km = Decimal('%d.%d' % (randint(135, 225), randint(2, 8)))
    t_hr = random.choice([Decimal('2.3'), Decimal('2.6'), Decimal('2.7'), Decimal('3.3')])
    v_exact = s_km / t_hr
    r_v_1 = _round_dec(v_exact, '0.1')
    r_v_0 = _round_dec(v_exact, '1')

    s2_km = Decimal('%d.%d' % (randint(240, 320), randint(1, 9)))
    rs2_10 = _round_dec(s2_km, '1E+1')
    rv_10 = _round_dec(v_exact, '1E+1')
    t2_est = rs2_10 / rv_10
    r_t2_est_1 = _round_dec(t2_est, '0.1')
    t2_exact = s2_km / v_exact
    r_t2_exact_2 = _round_dec(t2_exact, '0.01')

    ss, st, ss2 = _fmt_dec_fixed(s_km, 1), _fmt_dec_fixed(t_hr, 1), _fmt_dec_fixed(s2_km, 1)
    noidungcauhoi = ('Một ô tô đi quãng đường $%s\\text{ km}$ hết $%s$ giờ. Sau đó ô tô tiếp tục dự định đi quãng đường tiếp theo dài $%s\\text{ km}$ với cùng vận tốc trung bình đó. Xét tính đúng, sai của các khẳng định sau:' % (ss, st, ss2))

    p1 = [
        ('\\True Vận tốc trung bình của ô tô trên quãng đường đầu (làm tròn đến hàng phần mười) là $%s\\text{ km/h}$' % _fmt_dec_fixed(r_v_1, 1),
         'Đúng. Vận tốc trung bình là $v = %s : %s = %s\\ldots\\text{ (km/h)}$, làm tròn đến hàng phần mười được $%s\\text{ km/h}$.' % (ss, st, _fmt_dec_fixed(v_exact, 4), _fmt_dec_fixed(r_v_1, 1))),
        ('Vận tốc trung bình của ô tô trên quãng đường đầu (làm tròn đến hàng phần mười) là $%s\\text{ km/h}$' % _fmt_dec_fixed(r_v_1 + Decimal('0.5'), 1),
         'Sai. Phép chia $%s : %s = %s\\ldots$ làm tròn đến hàng phần mười phải được $%s\\text{ km/h}$.' % (ss, st, _fmt_dec_fixed(v_exact, 4), _fmt_dec_fixed(r_v_1, 1)))
    ]
    p2 = [
        ('\\True Làm tròn vận tốc trung bình của ô tô đến hàng đơn vị ta được $%s\\text{ km/h}$' % _fmt_dec_fixed(r_v_0, 0),
         'Đúng. Làm tròn $%s\\ldots$ đến hàng đơn vị được $%s\\text{ km/h}$.' % (_fmt_dec_fixed(v_exact, 4), _fmt_dec_fixed(r_v_0, 0))),
        ('Làm tròn quãng đường dự định $%s\\text{ km}$ đến hàng chục ta được $%s\\text{ km}$' % (ss2, _fmt_dec_fixed(rs2_10 + Decimal('10'), 0)),
         'Sai. Làm tròn $%s$ đến hàng chục phải được $%s\\text{ km}$.' % (ss2, _fmt_dec_fixed(rs2_10, 0)))
    ]
    p3 = [
        ('\\True Ước lượng thời gian đi quãng đường sau bằng cách làm tròn cả $%s\\text{ km}$ và vận tốc $v$ đến hàng chục ta được khoảng $%s$ giờ (làm tròn đến hàng phần mười)' % (ss2, _fmt_dec_fixed(r_t2_est_1, 1)),
         'Đúng. Ta làm tròn $%s \\approx %s\\text{ km}$, $v \\approx %s\\text{ km/h}$, suy ra thời gian ước lượng là $%s : %s \\approx %s$ (giờ).' % (ss2, _fmt_dec_fixed(rs2_10, 0), _fmt_dec_fixed(rv_10, 0), _fmt_dec_fixed(rs2_10, 0), _fmt_dec_fixed(rv_10, 0), _fmt_dec_fixed(r_t2_est_1, 1))),
        ('Ước lượng thời gian đi quãng đường sau theo cách làm tròn đến hàng chục là dưới $2$ giờ',
         'Sai. Thời gian ước lượng bằng $%s : %s \\approx %s$ giờ $> 2$ giờ.' % (_fmt_dec_fixed(rs2_10, 0), _fmt_dec_fixed(rv_10, 0), _fmt_dec_fixed(r_t2_est_1, 1)))
    ]
    p4 = [
        ('\\True Thời gian chính xác ô tô đi hết quãng đường sau (làm tròn đến hàng phần trăm) là $%s$ giờ' % _fmt_dec_fixed(r_t2_exact_2, 2),
         'Đúng. Thời gian chính xác là $%s : (%s : %s) = %s\\ldots$ (giờ), làm tròn đến hàng phần trăm được $%s$ giờ.' % (ss2, ss, st, _fmt_dec_fixed(t2_exact, 4), _fmt_dec_fixed(r_t2_exact_2, 2))),
        ('Thời gian chính xác ô tô đi hết quãng đường sau (làm tròn đến hàng phần trăm) là $%s$ giờ' % _fmt_dec_fixed(r_t2_exact_2 + Decimal('0.15'), 2),
         'Sai. Thời gian tính đúng là $%s$ giờ.' % _fmt_dec_fixed(r_t2_exact_2, 2))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
