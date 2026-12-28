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

def bt_dang10_p2_b1_c7_ds6(self):
    # Dạng 10: Tìm chữ số chưa biết a, b thỏa mãn hai bất đẳng thức so sánh số thập phân âm
    ip = random.choice([3, 5, 7, 8])
    d_lim1 = random.choice([2, 3])   # -ip,a4 > -ip,d_lim1 1 -> a can be 0..d_lim1-1 (since 4 > 1!)
    # Wait: compare -ip,a4 > -ip,d_lim1 1 <=> ip,a4 < ip,d_lim1 1.
    # If a = d_lim1, ip,d_lim1 4 > ip,d_lim1 1 -> fails! So a in {0, ..., d_lim1 - 1}!
    d_lim2 = random.choice([6, 7])   # -ip,5b < -ip,5 d_lim2 <=> ip,5b > ip,5 d_lim2 -> b in {d_lim2 + 1, ..., 9}
    max_a = d_lim1 - 1
    cnt_a = d_lim1
    min_b = d_lim2 + 1
    cnt_b = 9 - d_lim2

    num_max_a = '-%s,%s4' % (ip, max_a)
    num_min_b = '-%s,5%s' % (ip, min_b)

    noidungcauhoi = ('Cho $a$ và $b$ là hai chữ số ($0 \\le a, b \\le 9$) thỏa mãn đồng thời $-%s,a4 > -%s,%s1$ và $-%s,5b < -%s,5%s$. Xét tính đúng, sai của các khẳng định sau:' % (
        ip, ip, d_lim1, ip, ip, d_lim2
    ))

    l1 = [
        ('\\True Bất đẳng thức $-%s,a4 > -%s,%s1$ tương đương với $%s,a4 < %s,%s1$' % (ip, ip, d_lim1, ip, ip, d_lim1),
         'Đúng. So sánh hai số thập phân âm bằng cách đảo chiều so sánh hai số đối dương của chúng.'),
        ('Từ $-%s,a4 > -%s,%s1$ suy ra chữ số $a$ phải lớn hơn $%s$' % (ip, ip, d_lim1, d_lim1),
         'Sai. $%s,a4 < %s,%s1$ nên $a$ phải nhỏ hơn $%s$.' % (ip, ip, d_lim1, d_lim1))
    ]
    l2 = [
        ('\\True Có đúng $%s$ giá trị của chữ số $a$ thỏa mãn điều kiện bài toán' % cnt_a,
         'Đúng. Vì $%s,a4 < %s,%s1$ nên $a \\in \\{%s\\}$, gồm $%s$ giá trị.' % (ip, ip, d_lim1, ';\\;'.join(str(x) for x in range(cnt_a)), cnt_a)),
        ('Giá trị lớn nhất có thể của chữ số $a$ là $%s$' % d_lim1,
         'Sai. Nếu $a = %s$ thì $-%s,%s4 < -%s,%s1$ (không thỏa mãn). Vậy $a$ lớn nhất là $%s$.' % (d_lim1, ip, d_lim1, ip, d_lim1, max_a))
    ]
    l3 = [
        ('\\True Chữ số $b$ nhỏ nhất thỏa mãn điều kiện $-%s,5b < -%s,5%s$ là $b = %s$' % (ip, ip, d_lim2, min_b),
         'Đúng. Ta cần $%s,5b > %s,5%s$ nên $b > %s$, suy ra $b$ nhỏ nhất bằng $%s$.' % (ip, ip, d_lim2, d_lim2, min_b)),
        ('Có đúng $%s$ giá trị của chữ số $b$ thỏa mãn điều kiện' % (cnt_b + 1),
         'Sai. Vì $b > %s$ nên $b \\in \\{%s\\}$, chỉ có $%s$ giá trị.' % (d_lim2, ';\\;'.join(str(x) for x in range(min_b, 10)), cnt_b))
    ]
    l4 = [
        ('\\True Với mọi $a, b$ thỏa mãn bài toán, ta luôn có $-%s,a4 > -%s,5b$' % (ip, ip),
         'Đúng. Do $a \\le %s < 5$ nên $%s,a4 < %s,5b$, suy ra $-%s,a4 > -%s,5b$.' % (max_a, ip, ip, ip, ip)),
        ('Với $a = %s$ và $b = %s$ thì $-%s,a4 < -%s,5b$' % (max_a, min_b, ip, ip),
         'Sai. Ta có $%s > %s$.' % (num_max_a, num_min_b))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
