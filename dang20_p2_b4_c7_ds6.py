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

def bt_dang20_p2_b4_c7_ds6(self):
    # Dạng 20 (Thực tế + TikZ): Bản đồ tỉ lệ xích và chiều dài cây cầu / đoạn đường (Bài 7.31 B31)
    d_km = Decimal(random.choice(['3.6', '4.8', '5.4', '7.2', '8.4']))
    d_cm = d_km * Decimal(100000)
    scale1 = random.choice([50000, 100000])
    scale2 = 200000 if scale1 == 100000 else 100000
    map_cm1 = d_cm / Decimal(scale1)
    map_cm2 = d_cm / Decimal(scale2)
    main_km = d_km * Decimal(random.choice(['0.25', '0.4']))
    pct_main = _round_dec((main_km * Decimal(100)) / d_km, '0.1')

    sd_km, sd_cm = _fmt_dec(d_km), _fmt_dec(d_cm)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (6.0,0);\n'
        '\\draw[line width=1pt] (1.8,0) -- (1.8,1.5) (4.2,0) -- (4.2,1.5);\n'
        '\\draw[line width=1pt] (1.8,1.5) -- (0.6,0) (1.8,1.5) -- (1.2,0) (1.8,1.5) -- (2.4,0) (1.8,1.5) -- (3.0,0);\n'
        '\\draw[line width=1pt] (4.2,1.5) -- (3.0,0) (4.2,1.5) -- (3.6,0) (4.2,1.5) -- (4.8,0) (4.2,1.5) -- (5.4,0);\n'
        '\\draw[line width=1pt, <->] (0,-0.45) -- (6.0,-0.45) node[midway, below] {Tổng chiều dài: $%s\\text{ km}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % sd_km

    noidungcauhoi = ('Một cây cầu dây văng có tổng chiều dài thực tế là $%s\\text{ km}$, trong đó phần cầu chính dài $%s\\text{ km}$ (xem hình minh họa). Xét tính đúng, sai của các khẳng định sau:\n%s' % (sd_km, _fmt_dec(main_km), tikz))
    p1 = [
        ('\\True Đổi ra xăng-ti-mét, tổng chiều dài cây cầu bằng $%s\\text{ cm}$' % sd_cm,
         'Đúng. Vì $1\\text{ km} = 100\\,000\\text{ cm}$ nên $%s\\text{ km} = %s\\text{ cm}$.' % (sd_km, sd_cm)),
        ('Đổi ra xăng-ti-mét, tổng chiều dài cây cầu bằng $%s\\text{ cm}$' % _fmt_dec(d_km * Decimal(1000)),
         'Sai. $1\\text{ km} = 100\\,000\\text{ cm}$ chứ không phải $1\\,000\\text{ cm}$.')
    ]
    p2 = [
        ('\\True Trên bản đồ tỉ lệ xích $1 : %s$, chiều dài cây cầu được vẽ là $%s\\text{ cm}$' % (_fmt_dec(Decimal(scale1)), _fmt_dec(map_cm1)),
         'Đúng. Độ dài trên bản đồ là $%s : %s = %s\\text{ (cm)}$.' % (sd_cm, _fmt_dec(Decimal(scale1)), _fmt_dec(map_cm1))),
        ('Trên bản đồ tỉ lệ xích $1 : %s$, chiều dài cây cầu được vẽ là $%s\\text{ cm}$' % (_fmt_dec(Decimal(scale1)), _fmt_dec(map_cm1 * Decimal(10))),
         'Sai. Độ dài trên bản đồ phải bằng $%s\\text{ cm}$.' % _fmt_dec(map_cm1))
    ]
    p3 = [
        ('\\True Phần cầu chính chiếm $%s\\%%$ tổng chiều dài toàn cây cầu' % _fmt_dec(pct_main),
         'Đúng. Tỉ số phần trăm là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (_fmt_dec(main_km), sd_km, _fmt_dec(pct_main))),
        ('Phần cầu chính chiếm hơn $50\\%$ tổng chiều dài toàn cây cầu',
         'Sai. Phần cầu chính chỉ chiếm $%s\\%% < 50\\%%$.' % _fmt_dec(pct_main))
    ]
    p4 = [
        ('\\True Nếu vẽ trên bản đồ tỉ lệ xích $1 : %s$ thì chiều dài cây cầu trên bản đồ bằng $%s\\text{ cm}$' % (_fmt_dec(Decimal(scale2)), _fmt_dec(map_cm2)),
         'Đúng. Độ dài tương ứng là $%s : %s = %s\\text{ (cm)}$.' % (sd_cm, _fmt_dec(Decimal(scale2)), _fmt_dec(map_cm2))),
        ('Bản đồ tỉ lệ $1 : %s$ vẽ cây cầu dài hơn bản đồ tỉ lệ $1 : %s$' % (_fmt_dec(Decimal(scale2)), _fmt_dec(Decimal(scale1))),
         'Sai. Vì $%s > %s$ nên trên bản đồ tỉ lệ $1 : %s$ hình vẽ ngắn hơn ($%s\\text{ cm} < %s\\text{ cm}$).' % (_fmt_dec(Decimal(scale2)), _fmt_dec(Decimal(scale1)), _fmt_dec(Decimal(scale2)), _fmt_dec(map_cm2), _fmt_dec(map_cm1)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
