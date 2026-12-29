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

def bt_dang10_p2_b2_c7_ds6(self):
    # Dạng 10: Chọn hai số từ tập 4 số để tạo hiệu hoặc thương cho trước (mở rộng Thử thách nhỏ trang 34)
    a = -Fraction(random.choice([24, 32, 36, 48]), 10)  # -3,2
    b = -Fraction(random.choice([6, 75, 8]), 10 if random.choice([True, False]) else 100)
    b = -Fraction(random.choice([25, 45, 75]), 100)      # -0,75
    c = Fraction(random.choice([80, 120, 150]), 1)       # 120
    d = -Fraction(random.choice([1, 2]), 10)             # -0,1 (so a : d = 10*|a| or 5*|a|!)
    d = -Fraction(1, 10)
    # Pair for sub: c - b = 120 - (-0,75) = 120,75; b - c = -120,75
    # Pair for div: a : d = (-3,2) : (-0,1) = 32
    diff_target = c - b
    quot_target = a / d
    sa, sb, sc, sd = _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(d)
    s_diff = _fmt_dec(diff_target)
    s_quot = _fmt_dec(quot_target)

    noidungcauhoi = ('Trên bảng viết bốn số sau: $%s$; $%s$; $%s$; $%s$. Xét tính đúng, sai của các khẳng định sau:' % (sa, sb, sc, sd))
    l1 = [
        ('\\True Để thực hiện phép trừ được kết quả là $%s$, hai số được chọn theo đúng thứ tự là $%s$ và $%s$' % (s_diff, sc, sb),
         'Đúng. Vì $%s - (%s) = %s + %s = %s$.' % (sc, sb, sc, sb[1:], s_diff)),
        ('Phép tính $%s - %s$ cho kết quả là $%s$' % (sb, sc, s_diff),
         'Sai. $%s - %s = -%s$.' % (sb, sc, s_diff))
    ]
    l2 = [
        ('\\True Để thực hiện phép chia được kết quả là $%s$, hai số được chọn theo đúng thứ tự là $%s$ và $%s$' % (s_quot, sa, sd),
         'Đúng. Vì $(%s) : (%s) = %s$.' % (sa, sd, s_quot)),
        ('Nếu lấy $%s : (%s)$ cũng thu được kết quả là $%s$' % (sd, sa, s_quot),
         'Sai. $%s : (%s)$ nhỏ hơn $1$, còn $(%s) : (%s) = %s$.' % (sd, sa, sa, sd, s_quot))
    ]
    l3 = [
        ('\\True Tích của hai số $%s$ và $%s$ bằng $%s$' % (sc, sd, _fmt_dec(c * d)),
         'Đúng. $%s \\cdot (%s) = %s$.' % (sc, sd, _fmt_dec(c * d))),
        ('Tích của bốn số đã cho trên bảng là một số dương',
         'Sai. Trong bốn số có $3$ số âm và $1$ số dương nên tích cả bốn số mang dấu âm.')
    ]
    l4 = [
        ('\\True Hiệu lớn nhất có thể lập được từ hai trong bốn số trên là $%s$' % s_diff if c - a < c - b else
         '\\True Hiệu lớn nhất có thể lập được từ hai trong bốn số trên là $%s$' % _fmt_dec(c - a),
         'Đúng. Hiệu lớn nhất bằng số lớn nhất trừ số nhỏ nhất: $%s - (%s) = %s$.' % (sc, sa, _fmt_dec(c - a))),
        ('Hiệu của số lớn nhất và số nhỏ nhất trong bốn số trên là $%s$' % _fmt_dec(c + a),
         'Sai. Số nhỏ nhất là $%s$ nên hiệu là $%s - (%s) = %s$.' % (sa, sc, sa, _fmt_dec(c - a)))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
