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

def bt_dang18_p2_b3_c7_ds6(self):
    # Dạng 18 (Thực tế): Số liệu xuất khẩu nông sản - làm tròn hàng nghìn, hàng đơn vị triệu USD và tính giá trung bình (Vận dụng 1 B30)
    tons = randint(415, 585) * 1000 + random.choice([240, 385, 633, 780, 845])
    usd_m_int = randint(210, 295)
    usd_m_dec = random.choice([142372, 368415, 624510, 785124])
    usd_m = Decimal('%d.%06d' % (usd_m_int, usd_m_dec))
    prev_tons = tons - random.choice([18200, 23500, 31400])

    r_tons_thous = int(_round_dec(Decimal(tons), '1E+3'))
    r_usd_unit = _round_dec(usd_m, '1')
    # Average price USD/ton = (usd_m * 1_000_000) / tons
    avg_price = (usd_m * Decimal(1000000)) / Decimal(tons)
    r_avg_0 = _round_dec(avg_price, '1')
    diff_tons = tons - prev_tons
    r_diff_thous = int(_round_dec(Decimal(diff_tons), '1E+3'))

    noidungcauhoi = ('Theo thống kê xuất khẩu gạo của một cảng biển trong tháng, lượng gạo xuất khẩu đạt $%s$ tấn, thu về trị giá $%s$ triệu USD (biết tháng trước xuất khẩu được $%s$ tấn). Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_int_sep(tons), _fmt_dec_fixed(usd_m, 6), _fmt_int_sep(prev_tons)))

    p1 = [
        ('\\True Làm tròn sản lượng gạo xuất khẩu trong tháng đến hàng nghìn tấn ta được $%s$ nghìn tấn' % _fmt_int_sep(r_tons_thous // 1000),
         'Đúng. Làm tròn $%s$ đến hàng nghìn được $%s$, tức là $%s$ nghìn tấn.' % (_fmt_int_sep(tons), _fmt_int_sep(r_tons_thous), _fmt_int_sep(r_tons_thous // 1000))),
        ('Làm tròn sản lượng gạo xuất khẩu trong tháng đến hàng nghìn tấn ta được $%s$ nghìn tấn' % _fmt_int_sep((r_tons_thous // 1000) + 2),
         'Sai. Làm tròn $%s$ đến hàng nghìn cho kết quả $%s$ nghìn tấn.' % (_fmt_int_sep(tons), _fmt_int_sep(r_tons_thous // 1000)))
    ]
    p2 = [
        ('\\True Làm tròn trị giá xuất khẩu (tính bằng triệu USD) đến hàng đơn vị ta được $%s$ triệu USD' % _fmt_dec_fixed(r_usd_unit, 0),
         'Đúng. Làm tròn $%s$ đến hàng đơn vị được $%s$ triệu USD.' % (_fmt_dec_fixed(usd_m, 6), _fmt_dec_fixed(r_usd_unit, 0))),
        ('Làm tròn trị giá xuất khẩu (tính bằng triệu USD) đến hàng phần trăm ta được $%s$ triệu USD' % _fmt_dec_fixed(_round_dec(usd_m, '0.01') + Decimal('0.05'), 2),
         'Sai. Làm tròn $%s$ đến hàng phần trăm được $%s$ triệu USD.' % (_fmt_dec_fixed(usd_m, 6), _fmt_dec_fixed(_round_dec(usd_m, '0.01'), 2)))
    ]
    p3 = [
        ('\\True Giá xuất khẩu trung bình mỗi tấn gạo (làm tròn đến hàng đơn vị) đạt khoảng $%s$ USD/tấn' % _fmt_dec_fixed(r_avg_0, 0),
         'Đúng. Giá trung bình bằng $\\dfrac{%s \\cdot 1\\,000\\,000}{%s} \\approx %s$ USD/tấn, làm tròn đến hàng đơn vị được $%s$ USD/tấn.' % (_fmt_dec_fixed(usd_m, 6), _fmt_int_sep(tons), _fmt_dec_fixed(avg_price, 2), _fmt_dec_fixed(r_avg_0, 0))),
        ('Giá xuất khẩu trung bình mỗi tấn gạo (làm tròn đến hàng đơn vị) đạt khoảng $%s$ USD/tấn' % _fmt_dec_fixed(r_avg_0 + Decimal('15'), 0),
         'Sai. Giá trung bình là $%s$ USD/tấn, làm tròn đến hàng đơn vị được $%s$ USD/tấn.' % (_fmt_dec_fixed(avg_price, 2), _fmt_dec_fixed(r_avg_0, 0)))
    ]
    p4 = [
        ('\\True So với tháng trước, sản lượng tháng này tăng thêm khoảng $%s$ nghìn tấn (khi làm tròn mức tăng đến hàng nghìn)' % _fmt_int_sep(r_diff_thous // 1000),
         'Đúng. Lượng tăng chính xác là $%s - %s = %s$ (tấn), làm tròn đến hàng nghìn được $%s$ nghìn tấn.' % (_fmt_int_sep(tons), _fmt_int_sep(prev_tons), _fmt_int_sep(diff_tons), _fmt_int_sep(r_diff_thous // 1000))),
        ('So với tháng trước, sản lượng tháng này tăng thêm khoảng $%s$ nghìn tấn' % _fmt_int_sep((r_diff_thous // 1000) + 5),
         'Sai. Mức tăng là $%s$ tấn, làm tròn đến hàng nghìn được $%s$ nghìn tấn.' % (_fmt_int_sep(diff_tons), _fmt_int_sep(r_diff_thous // 1000)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
