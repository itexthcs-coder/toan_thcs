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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d, 'f')
    if '.' in s:
        ip, fp = s.split('.')
        fp = fp.rstrip('0')
        s = ip + '.' + fp if fp else ip
    if s == '-0':
        s = '0'
    neg = s.startswith('-')
    body = s[1:] if neg else s
    if '.' in body:
        ip, fp = body.split('.')
    else:
        ip, fp = body, ''
    if len(ip) >= 4:
        ip = '{:,}'.format(int(ip)).replace(',', '\\,')
    return ('-' if neg else '') + ip + (',' + fp if fp else '')


def _round_dec(d, q_str):
    q = Decimal(q_str)
    neg = d < 0
    r = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if r == 0:
        return Decimal('0')
    return -r if neg else r


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return _fmt_dec(Decimal(f.numerator))
    if f.numerator < 0:
        return '-\\dfrac{%d}{%d}' % (-f.numerator, f.denominator)
    return '\\dfrac{%d}{%d}' % (f.numerator, f.denominator)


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

def bt_dang19_p2_b4_c7_ds6(self):
    # Dạng 19 (Thực tế + TikZ): Thể tích phòng học và thành phần các khí trong không khí (Vận dụng 2 B31)
    L = Decimal(random.choice(['7.5', '8.0', '9.0']))
    W = Decimal(random.choice(['5.0', '6.0']))
    H = Decimal(random.choice(['3.2', '3.5', '4.0']))
    V = L * W * H
    p_oxy = Decimal(21)
    p_nit = Decimal(78)
    p_oth = Decimal(1)
    V_oxy = (V * p_oxy) / Decimal(100)
    V_nit = (V * p_nit) / Decimal(100)
    V_oth = (V * p_oth) / Decimal(100)
    ratio_no = _round_dec(p_nit / p_oxy, '0.01')

    sL, sW, sH, sV = _fmt_dec(L), _fmt_dec(W), _fmt_dec(H), _fmt_dec(V)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (1.5cm);\n'
        '\\draw[line width=1pt] (0,0) -- (1.5,0);\n'
        '\\draw[line width=1pt] (0,0) -- (0.37,1.45);\n'
        '\\draw[line width=1pt] (0,0) -- (0.28,1.47);\n'
        '\\node[right] at (1.6,0.55) {Khí oxygen: $21\\%$};\n'
        '\\node[above] at (0.35,1.6) {Hơi nước và khí khác};\n'
        '\\node[left] at (-1.6,-0.25) {Khí nitrogen: $78\\%$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Trong điều kiện thông thường, tỉ lệ phần trăm thể tích các khí trong không khí được minh họa bằng biểu đồ dưới đây. Một căn phòng dạng hình hộp chữ nhật có chiều dài $%s\\text{ m}$, chiều rộng $%s\\text{ m}$ và chiều cao $%s\\text{ m}$. Xét tính đúng, sai của các khẳng định sau:\n%s' % (sL, sW, sH, tikz))
    p1 = [
        ('\\True Thể tích không khí trong căn phòng bằng $%s\\text{ m}^3$' % sV,
         'Đúng. Thể tích phòng là $%s \\cdot %s \\cdot %s = %s\\text{ (m}^3\\text{)}$.' % (sL, sW, sH, sV)),
        ('Thể tích không khí trong căn phòng bằng $%s\\text{ m}^3$' % _fmt_dec(V + Decimal(15)),
         'Sai. $V = %s \\cdot %s \\cdot %s = %s\\text{ m}^3$.' % (sL, sW, sH, sV))
    ]
    p2 = [
        ('\\True Hơi nước và các khí khác chiếm $1\\%%$ thể tích không khí, tương ứng bằng $%s\\text{ m}^3$ trong phòng' % _fmt_dec(V_oth),
         'Đúng. Tỉ số phần trăm của hơi nước và khí khác là $100\\%% - 78\\%% - 21\\%% = 1\\%%$, tương ứng $%s \\cdot \\dfrac{1}{100} = %s\\text{ (m}^3\\text{)}$.' % (sV, _fmt_dec(V_oth))),
        ('Hơi nước và các khí khác chiếm $2\\%$ thể tích không khí',
         'Sai. $100\\% - 78\\% - 21\\% = 1\\%$.')
    ]
    p3 = [
        ('\\True Lượng khí oxygen trong căn phòng có thể tích bằng $%s\\text{ m}^3$' % _fmt_dec(V_oxy),
         'Đúng. Thể tích khí oxygen là $%s \\cdot \\dfrac{21}{100} = %s\\text{ (m}^3\\text{)}$.' % (sV, _fmt_dec(V_oxy))),
        ('Lượng khí oxygen trong căn phòng có thể tích lớn hơn lượng khí nitrogen',
         'Sai. Oxygen chiếm $21\\%%$ ($%s\\text{ m}^3$) còn nitrogen chiếm $78\\%%$ ($%s\\text{ m}^3$).' % (_fmt_dec(V_oxy), _fmt_dec(V_nit)))
    ]
    p4 = [
        ('\\True Lượng khí nitrogen trong phòng nhiều hơn lượng khí oxygen là $%s\\text{ m}^3$' % _fmt_dec(V_nit - V_oxy),
         'Đúng. $%s - %s = %s\\text{ (m}^3\\text{)}$.' % (_fmt_dec(V_nit), _fmt_dec(V_oxy), _fmt_dec(V_nit - V_oxy))),
        ('Tỉ số giữa thể tích khí nitrogen và thể tích khí oxygen nhỏ hơn $3$',
         'Sai. Tỉ số đó bằng $\\dfrac{78}{21} \\approx %s > 3$.' % _fmt_dec(ratio_no))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
