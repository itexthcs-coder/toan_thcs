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

def bt_dang10_p2_b3_c7_ds6(self):
    # Dạng 10: Tìm chữ số chưa biết thỏa mãn điều kiện làm tròn số thập phân
    ip = randint(4, 29)
    d1 = randint(1, 8)
    d3 = randint(1, 9)
    target_up = random.choice([True, False])
    target = Decimal('%d.%d' % (ip, d1 + 1)) if target_up else Decimal('%d.%d' % (ip, d1))
    starget = _fmt_dec_fixed(target, 1)

    noidungcauhoi = ('Cho số thập phân $A = %d,%d*%d$ (với $*$ là một chữ số). Biết rằng khi làm tròn số $A$ đến hàng phần mười ta được kết quả là $%s$. Xét tính đúng, sai của các khẳng định sau:' % (ip, d1, d3, starget))

    if target_up:
        valid_digits = [5, 6, 7, 8, 9]
        p1 = [
            ('\\True Chữ số $*$ phải thỏa mãn điều kiện $* \\ge 5$',
             'Đúng. Để làm tròn đến hàng phần mười tăng từ $%d$ lên $%d$, chữ số hàng phần trăm $*$ phải lớn hơn hoặc bằng $5$.' % (d1, d1 + 1)),
            ('Chữ số $*$ phải thỏa mãn điều kiện $* < 5$',
             'Sai. Nếu $* < 5$ thì khi làm tròn đến hàng phần mười ta giữ nguyên chữ số $%d$, được $%d,%d$.' % (d1, ip, d1))
        ]
        p2 = [
            ('\\True Có tất cả $5$ chữ số có thể thay vào vị trí dấu $*$ là $5; 6; 7; 8; 9$',
             'Đúng. Các chữ số thỏa mãn $* \\ge 5$ gồm $5; 6; 7; 8; 9$ (tổng cộng $5$ chữ số).'),
            ('Có tất cả $4$ chữ số có thể thay vào vị trí dấu $*$',
             'Sai. Vì dấu $*$ có thể nhận $5$ giá trị là $5; 6; 7; 8; 9$.')
        ]
        p3 = [
            ('\\True Giá trị nhỏ nhất của $*$ là $5$ và giá trị lớn nhất của $*$ là $9$',
             'Đúng. Trong tập $\\{5; 6; 7; 8; 9\\}$, chữ số nhỏ nhất là $5$ và lớn nhất là $9$.'),
            ('Tổng các chữ số có thể thay cho $*$ bằng $30$',
             'Sai. Tổng các chữ số thỏa mãn là $5 + 6 + 7 + 8 + 9 = 35$.')
        ]
        p4 = [
            ('\\True Với mọi cách chọn $*$ thỏa mãn bài toán, số $A$ làm tròn đến hàng đơn vị đều được $%s$' % _fmt_dec_fixed(_round_dec(Decimal('%d.%d5%d' % (ip, d1, d3)), '1'), 0),
             'Đúng. Khi làm tròn đến hàng đơn vị, ta chỉ xét chữ số hàng phần mười là $%d$, không phụ thuộc vào $*$ nên luôn được $%s$.' % (d1, _fmt_dec_fixed(_round_dec(Decimal('%d.%d5%d' % (ip, d1, d3)), '1'), 0))),
            ('Nếu thay dấu $*$ bằng $4$ thì làm tròn $A$ đến hàng phần mười vẫn được $%s$' % starget,
             'Sai. Nếu $* = 4$ thì $A = %d,%d4%d$, làm tròn đến hàng phần mười được $%d,%d$.' % (ip, d1, d3, ip, d1))
        ]
    else:
        p1 = [
            ('\\True Chữ số $*$ phải thỏa mãn điều kiện $* < 5$',
             'Đúng. Để làm tròn đến hàng phần mười vẫn giữ nguyên chữ số $%d$, chữ số hàng phần trăm $*$ phải nhỏ hơn $5$.' % d1),
            ('Chữ số $*$ phải thỏa mãn điều kiện $* \\le 5$',
             'Sai. Nếu $* = 5$ thì kết quả làm tròn sẽ tăng lên $%d,%d$.' % (ip, d1 + 1))
        ]
        p2 = [
            ('\\True Có tất cả $5$ chữ số có thể thay vào vị trí dấu $*$ là $0; 1; 2; 3; 4$',
             'Đúng. Chữ số hàng phần trăm $*$ có thể là $0; 1; 2; 3; 4$ (có $5$ chữ số).'),
            ('Có tất cả $4$ chữ số có thể thay vào vị trí dấu $*$ là $1; 2; 3; 4$',
             'Sai. Chữ số $*$ còn có thể bằng $0$, nên có tất cả $5$ giá trị.')
        ]
        p3 = [
            ('\\True Giá trị lớn nhất của $A$ thỏa mãn điều kiện là $%d,%d4%d$' % (ip, d1, d3),
             'Đúng. Vì $*$ lớn nhất bằng $4$ nên $A$ lớn nhất là $%d,%d4%d$.' % (ip, d1, d3)),
            ('Tổng các chữ số có thể thay cho $*$ bằng $15$',
             'Sai. Tổng các chữ số thỏa mãn là $0 + 1 + 2 + 3 + 4 = 10$.')
        ]
        p4 = [
            ('\\True Khi $* = 4$, làm tròn $A$ đến hàng phần trăm được $%s$' % _fmt_dec_fixed(_round_dec(Decimal('%d.%d4%d' % (ip, d1, d3)), '0.01'), 2),
             'Đúng. Khi $* = 4$, $A = %d,%d4%d$ có chữ số hàng phần nghìn là $%d$ nên làm tròn đến hàng phần trăm được $%s$.' % (ip, d1, d3, d3, _fmt_dec_fixed(_round_dec(Decimal('%d.%d4%d' % (ip, d1, d3)), '0.01'), 2))),
            ('Nếu thay dấu $*$ bằng $5$ thì làm tròn $A$ đến hàng phần mười vẫn được $%s$' % starget,
             'Sai. Nếu $* = 5$ thì làm tròn đến hàng phần mười cho kết quả $%d,%d$.' % (ip, d1 + 1))
        ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
