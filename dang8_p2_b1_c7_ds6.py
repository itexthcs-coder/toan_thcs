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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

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

def bt_dang8_p2_b1_c7_ds6(self):
    # Dạng 8: So sánh hỗn hợp hai phân số (mẫu 20, 25) với hai số thập phân âm
    n20 = -random.choice([7, 9, 11, 13])   # /20 -> 5*n20 / 100
    n25 = -random.choice([8, 11, 12, 14])  # /25 -> 4*n25 / 100
    v20 = n20 * 5
    v25 = n25 * 4
    while v20 == v25:
        n25 = -random.choice([8, 11, 12, 14, 16])
        v25 = n25 * 4

    s20 = _fmt_dec_int_p10(v20, 2)
    s25 = _fmt_dec_int_p10(v25, 2)
    v_mid = (v20 + v25) // 2
    if v_mid == v20 or v_mid == v25:
        v_mid = min(v20, v25) - 3
    s_mid = _fmt_dec_int_p10(v_mid, 2)
    v_low = min(v20, v25) - random.choice([5, 7])
    s_low = _fmt_dec_int_p10(v_low, 2)

    sym_20_25 = '<' if v20 < v25 else '>'
    opp_20_25 = '>' if sym_20_25 == '<' else '<'
    f_max = '\\dfrac{%s}{20}' % n20 if v20 > v25 else '\\dfrac{%s}{25}' % n25
    f_min = '\\dfrac{%s}{25}' % n25 if v20 > v25 else '\\dfrac{%s}{20}' % n20

    noidungcauhoi = ('Cho bốn số $a = \\dfrac{%s}{20}$; $b = \\dfrac{%s}{25}$; $c = %s$ và $d = %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        n20, n25, s_mid, s_low
    ))

    l1 = [
        ('\\True Khi viết dưới dạng số thập phân, ta có $a = %s$ và $b = %s$' % (s20, s25),
         'Đúng. $a = \\dfrac{%s}{20} = \\dfrac{%s}{100} = %s$ và $b = \\dfrac{%s}{25} = \\dfrac{%s}{100} = %s$.' % (n20, v20, s20, n25, v25, s25)),
        ('Khi viết dưới dạng số thập phân, ta có $a = %s$' % _fmt_dec_int_p10(n20 * 2, 2),
         'Sai. $a = \\dfrac{%s}{20} = \\dfrac{%s}{100} = %s$.' % (n20, v20, s20))
    ]
    l2 = [
        ('\\True So sánh $a$ và $b$, ta được $\\dfrac{%s}{20} %s \\dfrac{%s}{25}$' % (n20, sym_20_25, n25),
         'Đúng. Vì $%s %s %s$ nên $a %s b$.' % (s20, sym_20_25, s25, sym_20_25)),
        ('So sánh $a$ và $b$, ta được $\\dfrac{%s}{20} %s \\dfrac{%s}{25}$' % (n20, opp_20_25, n25),
         'Sai. Sau khi đổi ra số thập phân, $a = %s$ và $b = %s$ cho $a %s b$.' % (s20, s25, sym_20_25))
    ]
    l3 = [
        ('\\True Số lớn nhất trong bốn số đã cho là $%s$' % f_max,
         'Đúng. Ta có $%s < %s$ và cả $c, d$ đều nhỏ hơn $%s$.' % (s_low, s_mid, f_max) if v_mid != (v20 + v25)//2 else
         'Đúng. Trong bốn số $%s; %s; %s; %s$, số lớn nhất là $%s$.' % (s20, s25, s_mid, s_low, f_max)),
        ('Số lớn nhất trong bốn số đã cho là $d = %s$' % s_low,
         'Sai. $d = %s$ là số nhỏ nhất trong bốn số.' % s_low)
    ]
    # Make sure l3 stays true even if v_mid is between v20 and v25: max(v20, v25) is strictly greater than both v_mid and v_low!
    l4 = [
        ('\\True Số nhỏ nhất trong bốn số là $d = %s$' % s_low,
         'Đúng. Vì $%s$ nhỏ hơn cả $%s$, $%s$ và $%s$.' % (s_low, s_mid, s20, s25)),
        ('Số $c = %s$ lớn hơn cả hai phân số $a$ và $b$' % s_mid,
         'Sai. $c = %s$ nhỏ hơn $%s$ ($%s$).' % (s_mid, f_max, _fmt_dec_int_p10(max(v20, v25), 2)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
