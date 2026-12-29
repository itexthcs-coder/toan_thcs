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

def bt_dang16_p2_b3_c7_ds6(self):
    # Dạng 16 (Thực tế): Ước lượng chi phí mua đồ dùng học tập và kiểm tra đủ tiền (Bài 7.16 B30)
    n_vo = randint(12, 18)
    p_vo = random.choice([5400, 5800, 6200, 6400])
    n_bi = randint(4, 7)
    p_bi = random.choice([2800, 3200, 3700])
    n_chi = randint(6, 10)
    p_chi = random.choice([2900, 3100, 3900])

    # Round prices to nearest 1000
    rp_vo = int(_round_dec(Decimal(p_vo), '1E+3'))
    rp_bi = int(_round_dec(Decimal(p_bi), '1E+3'))
    rp_chi = int(_round_dec(Decimal(p_chi), '1E+3'))

    est_total = n_vo * rp_vo + n_bi * rp_bi + n_chi * rp_chi
    exact_total = n_vo * p_vo + n_bi * p_bi + n_chi * p_chi
    # Budget slightly above or below exact_total
    enough = random.choice([True, False])
    if enough:
        budget = ((max(exact_total, est_total) + 9999) // 10000) * 10000 + 10000
    else:
        budget = ((min(exact_total, est_total) - 5000) // 10000) * 10000

    diff = abs(budget - exact_total)

    noidungcauhoi = ('Mẹ cho An $%s$ đồng để mua đồ dùng học tập. An dự định mua $%d$ quyển vở giá $%s$ đồng/quyển, $%d$ chiếc bút bi giá $%s$ đồng/chiếc và $%d$ chiếc bút chì giá $%s$ đồng/chiếc. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_int_sep(budget), n_vo, _fmt_int_sep(p_vo), n_bi, _fmt_int_sep(p_bi), n_chi, _fmt_int_sep(p_chi)))

    p1 = [
        ('\\True Khi làm tròn giá tiền mỗi loại đến hàng nghìn thì giá một quyển vở khoảng $%s$ đồng và một chiếc bút bi khoảng $%s$ đồng' % (_fmt_int_sep(rp_vo), _fmt_int_sep(rp_bi)),
         'Đúng. Giá vở $%s \\approx %s$ đồng, giá bút bi $%s \\approx %s$ đồng.' % (_fmt_int_sep(p_vo), _fmt_int_sep(rp_vo), _fmt_int_sep(p_bi), _fmt_int_sep(rp_bi))),
        ('Khi làm tròn giá tiền mỗi loại đến hàng nghìn thì giá một quyển vở khoảng $%s$ đồng' % _fmt_int_sep(rp_vo + 1000),
         'Sai. Làm tròn $%s$ đến hàng nghìn được $%s$ đồng.' % (_fmt_int_sep(p_vo), _fmt_int_sep(rp_vo)))
    ]
    p2 = [
        ('\\True Tổng số tiền An ước lượng phải trả (theo giá đã làm tròn đến hàng nghìn) là $%s$ đồng' % _fmt_int_sep(est_total),
         'Đúng. Tổng tiền ước lượng: $%d \\cdot %s + %d \\cdot %s + %d \\cdot %s = %s$ (đồng).' % (n_vo, _fmt_int_sep(rp_vo), n_bi, _fmt_int_sep(rp_bi), n_chi, _fmt_int_sep(rp_chi), _fmt_int_sep(est_total))),
        ('Tổng số tiền An ước lượng phải trả (theo giá đã làm tròn đến hàng nghìn) là $%s$ đồng' % _fmt_int_sep(est_total + 10000),
         'Sai. Tổng tiền ước lượng đúng bằng $%s$ đồng.' % _fmt_int_sep(est_total))
    ]
    p3 = [
        ('\\True Tổng số tiền chính xác An cần trả cho toàn bộ số đồ dùng là $%s$ đồng' % _fmt_int_sep(exact_total),
         'Đúng. Số tiền chính xác là $%d \\cdot %s + %d \\cdot %s + %d \\cdot %s = %s$ (đồng).' % (n_vo, _fmt_int_sep(p_vo), n_bi, _fmt_int_sep(p_bi), n_chi, _fmt_int_sep(p_chi), _fmt_int_sep(exact_total))),
        ('Tổng số tiền chính xác An cần trả là $%s$ đồng' % _fmt_int_sep(exact_total + 4000),
         'Sai. Tổng số tiền chính xác phải là $%s$ đồng.' % _fmt_int_sep(exact_total))
    ]
    if enough:
        p4 = [
            ('\\True Với số tiền mẹ cho, An đủ tiền mua theo dự định và còn thừa $%s$ đồng' % _fmt_int_sep(diff),
             'Đúng. Vì $%s > %s$ nên An đủ tiền mua và còn thừa $%s - %s = %s$ (đồng).' % (_fmt_int_sep(budget), _fmt_int_sep(exact_total), _fmt_int_sep(budget), _fmt_int_sep(exact_total), _fmt_int_sep(diff))),
            ('An không đủ tiền để mua hết số đồ dùng học tập theo dự định',
             'Sai. Tổng tiền phải trả là $%s$ đồng, ít hơn $%s$ đồng mẹ cho nên An vẫn đủ tiền.' % (_fmt_int_sep(exact_total), _fmt_int_sep(budget)))
        ]
    else:
        p4 = [
            ('\\True An không đủ tiền để mua theo dự định và còn thiếu $%s$ đồng' % _fmt_int_sep(diff),
             'Đúng. Vì $%s > %s$ nên An không đủ tiền và còn thiếu $%s - %s = %s$ (đồng).' % (_fmt_int_sep(exact_total), _fmt_int_sep(budget), _fmt_int_sep(exact_total), _fmt_int_sep(budget), _fmt_int_sep(diff))),
            ('An đủ tiền để mua hết số đồ dùng học tập theo dự định',
             'Sai. Tổng tiền cần trả là $%s$ đồng, nhiều hơn $%s$ đồng mẹ cho nên An không đủ tiền.' % (_fmt_int_sep(exact_total), _fmt_int_sep(budget)))
        ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
