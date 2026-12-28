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

def bt_dang4_p2_b1_c7_ds6(self):
    # Dạng 4: Chuyển đổi phân số tối giản sang số thập phân âm rồi tìm số đối dạng phân số thập phân
    choices = [(-3, 4, 25, 2), (-7, 20, 5, 2), (-9, 25, 4, 2), (-3, 8, 125, 3), (-7, 40, 25, 3), (-11, 50, 2, 2)]
    num, den, mult, pow10 = random.choice(choices)
    p10_den = 10 ** pow10
    num10 = num * mult
    dec_s = _fmt_dec_int_p10(num10, pow10)
    opp_s = _fmt_dec_int_p10(-num10, pow10)
    den_fmt = '1\\,000' if p10_den == 1000 else str(p10_den)

    noidungcauhoi = ('Cho phân số $A = \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (num, den))

    l1 = [
        ('\\True Có thể đưa $A$ về phân số thập phân bằng cách nhân cả tử và mẫu với $%s$, được $\\dfrac{%s}{%s}$' % (mult, num10, den_fmt),
         'Đúng. Ta có $A = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$.' % (num, mult, den, mult, num10, den_fmt)),
        ('Phân số $A$ không thể đưa về phân số thập phân vì mẫu số $%s$ không chia hết cho $10$' % den,
         'Sai. $%s$ là ước của $%s$ nên ta nhân cả tử và mẫu với $%s$ để được $\\dfrac{%s}{%s}$.' % (den, den_fmt, mult, num10, den_fmt))
    ]
    l2 = [
        ('\\True Viết $A$ dưới dạng số thập phân ta được $A = %s$' % dec_s,
         'Đúng. Từ $A = \\dfrac{%s}{%s}$ ta viết được $A = %s$.' % (num10, den_fmt, dec_s)),
        ('Viết $A$ dưới dạng số thập phân ta được $A = %s$' % _fmt_dec_int_p10(num10, pow10 - 1),
         'Sai. Mẫu số là $%s$ nên phần thập phân có $%s$ chữ số, tức $A = %s$.' % (den_fmt, pow10, dec_s))
    ]
    l3 = [
        ('\\True Số đối của $A$ viết dưới dạng số thập phân là $%s$' % opp_s,
         'Đúng. Vì $A = %s$ nên số đối của $A$ là $%s$.' % (dec_s, opp_s)),
        ('Số đối của $A$ viết dưới dạng số thập phân là $%s$' % dec_s,
         'Sai. Số $%s$ chính là $A$; số đối của $A$ phải là số dương $%s$.' % (dec_s, opp_s))
    ]
    l4 = [
        ('\\True Số đối của $A$ viết dưới dạng phân số thập phân là $\\dfrac{%s}{%s}$' % (-num10, den_fmt),
         'Đúng. Số đối của $\\dfrac{%s}{%s}$ là $\\dfrac{%s}{%s}$.' % (num10, den_fmt, -num10, den_fmt)),
        ('Số đối của $A$ viết dưới dạng phân số là $\\dfrac{%s}{%s}$' % (num, den),
         'Sai. Số đối của $\\dfrac{%s}{%s}$ là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (num, den, -num, den, -num10, den_fmt))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
