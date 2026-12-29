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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _fmt_op(s):
    if s.startswith('-'):
        return '(%s)' % s
    return s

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

def bt_dang3_p2_b2_c7_ds6(self):
    # Dạng 3: Phân tích tích và thương của hai số thập phân âm (nhiều chữ số phần thập phân)
    # Pick b = -1.25 or -0.8 or -0.4, q_abs = 2.4 or 3.6 or 4.8 -> a = -q_abs * |b|
    b_abs = Fraction(random.choice([25, 45, 75, 125]), 100)
    q_abs = Fraction(random.choice([24, 32, 36, 48]), 10)
    a_abs = q_abs * b_abs
    a, b = -a_abs, -b_abs
    prod = a * b
    quot = a / b
    sa, sb, s_prod, s_quot = _fmt_dec(a), _fmt_dec(b), _fmt_dec(prod), _fmt_dec(quot)

    noidungcauhoi = ('Cho hai số thập phân âm $a = %s$ và $b = %s$. Xét tính đúng, sai của các khẳng định sau:' % (sa, sb))
    l1 = [
        ('\\True Tích $a \\cdot b$ là một số dương bằng $%s$' % s_prod,
         'Đúng. Nhân hai số thập phân cùng dấu âm: $(%s) \\cdot (%s) = %s \\cdot %s = %s$.' % (sa, sb, sa[1:], sb[1:], s_prod)),
        ('Tích $a \\cdot b$ là một số âm bằng $-%s$' % s_prod,
         'Sai. Tích của hai số âm là một số dương, bằng $%s$.' % s_prod)
    ]
    l2 = [
        ('\\True Thương $a : b$ bằng $%s$' % s_quot,
         'Đúng. Chia hai số cùng dấu âm: $(%s) : (%s) = %s : %s = %s$.' % (sa, sb, sa[1:], sb[1:], s_quot)),
        ('Thương $a : b$ bằng $-%s$' % s_quot,
         'Sai. Thương của hai số cùng dấu là số dương: $a : b = %s$.' % s_quot)
    ]
    l3 = [
        ('\\True Tích $(-a) \\cdot b$ có giá trị bằng $-%s$' % s_prod,
         'Đúng. Vì $-a = %s > 0$ và $b = %s < 0$ nên $(-a) \\cdot b = -%s$.' % (sa[1:], sb, s_prod)),
        ('Thương $(-a) : b$ bằng $%s$' % s_quot,
         'Sai. $-a$ và $b$ trái dấu nên $(-a) : b = -%s$.' % s_quot)
    ]
    l4 = [
        ('\\True Giá trị của $a \\cdot b$ %s giá trị của $a : b$' % ('lớn hơn' if prod > quot else 'nhỏ hơn'),
         'Đúng. Ta có $a \\cdot b = %s$ và $a : b = %s$, rõ ràng $%s %s %s$.' % (s_prod, s_quot, s_prod, '>' if prod > quot else '<', s_quot)),
        ('Vì $|b| %s 1$ nên $a : b$ %s $a \\cdot b$' % ('<' if b_abs < 1 else '>', '<' if b_abs < 1 else '>'),
         'Sai. Thực tế $a \\cdot b = %s$ và $a : b = %s$.' % (s_prod, s_quot))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
