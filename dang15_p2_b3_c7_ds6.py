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

def bt_dang15_p2_b3_c7_ds6(self):
    # Dạng 15: Trục số với hai điểm M (âm), N (dương) và phân tích làm tròn (TikZ cố định tọa độ)
    m_int = randint(2, 4)
    m_dec = random.choice([18, 36, 54, 78])
    m_val = -Decimal('%d.%02d' % (m_int, m_dec))
    n_int = randint(2, 4)
    n_dec = random.choice([14, 46, 63, 87])
    n_val = Decimal('%d.%02d' % (n_int, n_dec))

    rm_0 = _round_dec(m_val, '1')
    rm_1 = _round_dec(m_val, '0.1')
    rn_0 = _round_dec(n_val, '1')
    rn_1 = _round_dec(n_val, '0.1')
    dist_mn = n_val - m_val
    dist_r1 = _round_dec(dist_mn, '0.1')
    dist_est = rn_0 - rm_0

    sm = _fmt_dec_fixed(m_val, 2)
    sn = _fmt_dec_fixed(n_val, 2)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-4.2,0) -- (4.2,0);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (M) at (-2.4,0);\n'
        '\\coordinate (N) at (2.7,0);\n'
        '\\fill (O) circle (1.2pt) node[below=4pt] {$0$};\n'
        '\\fill (M) circle (1.5pt) node[above=4pt] {$M$} node[below=4pt] {$%s$};\n'
        '\\fill (N) circle (1.5pt) node[above=4pt] {$N$} node[below=4pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sm, sn)

    noidungcauhoi = ('Trên trục số dưới đây cho điểm $M$ biểu diễn số $%s$ và điểm $N$ biểu diễn số $%s$. Xét tính đúng, sai của các khẳng định sau:\n%s' % (sm, sn, tikz))
    p1 = [
        ('\\True Làm tròn số biểu diễn điểm $M$ đến hàng đơn vị được $%s$' % _fmt_dec_fixed(rm_0, 0),
         'Đúng. Làm tròn số đối $%s$ đến hàng đơn vị được $%s$, suy ra kết quả là $%s$.' % (_fmt_dec_fixed(-m_val, 2), _fmt_dec_fixed(-rm_0, 0), _fmt_dec_fixed(rm_0, 0))),
        ('Làm tròn số biểu diễn điểm $M$ đến hàng đơn vị được $%s$' % _fmt_dec_fixed(rm_0 + (Decimal('1') if m_dec >= 50 else Decimal('-1')), 0),
         'Sai. Số $%s$ làm tròn đến hàng đơn vị phải được $%s$.' % (sm, _fmt_dec_fixed(rm_0, 0)))
    ]
    p2 = [
        ('\\True Làm tròn số biểu diễn điểm $N$ đến hàng phần mười được $%s$' % _fmt_dec_fixed(rn_1, 1),
         'Đúng. Làm tròn $%s$ đến hàng phần mười được $%s$.' % (sn, _fmt_dec_fixed(rn_1, 1))),
        ('Làm tròn số biểu diễn điểm $N$ đến hàng phần mười được $%s$' % _fmt_dec_fixed(rn_1 + Decimal('0.2'), 1),
         'Sai. Làm tròn $%s$ đến hàng phần mười cho kết quả $%s$.' % (sn, _fmt_dec_fixed(rn_1, 1)))
    ]
    p3 = [
        ('\\True Độ dài đoạn thẳng $MN$ (tính bằng khoảng cách từ $M$ đến $N$) sau khi làm tròn đến hàng phần mười là $%s$' % _fmt_dec_fixed(dist_r1, 1),
         'Đúng. Khoảng cách $MN = %s - (%s) = %s$, làm tròn đến hàng phần mười được $%s$.' % (sn, sm, _fmt_dec_fixed(dist_mn, 2), _fmt_dec_fixed(dist_r1, 1))),
        ('Độ dài đoạn thẳng $MN$ chính xác bằng $%s$' % _fmt_dec_fixed(abs(n_val + m_val), 2),
         'Sai. Khoảng cách giữa hai điểm $M$ và $N$ trên trục số là $%s - (%s) = %s$.' % (sn, sm, _fmt_dec_fixed(dist_mn, 2)))
    ]
    p4 = [
        ('\\True Nếu ước lượng khoảng cách $MN$ bằng cách làm tròn tọa độ của $M$ và $N$ đến hàng đơn vị thì được $%s$' % _fmt_dec_fixed(dist_est, 0),
         'Đúng. Ta có $M \\approx %s$, $N \\approx %s$, nên ước lượng $MN \\approx %s - (%s) = %s$.' % (_fmt_dec_fixed(rm_0, 0), _fmt_dec_fixed(rn_0, 0), _fmt_dec_fixed(rn_0, 0), _fmt_dec_fixed(rm_0, 0), _fmt_dec_fixed(dist_est, 0))),
        ('Số đối của hoành độ điểm $M$ khi làm tròn đến hàng phần mười là $%s$' % _fmt_dec_fixed(rm_1, 1),
         'Sai. Số đối của $%s$ là $%s$, làm tròn đến hàng phần mười phải là số dương $%s$.' % (sm, _fmt_dec_fixed(-m_val, 2), _fmt_dec_fixed(-rm_1, 1)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
