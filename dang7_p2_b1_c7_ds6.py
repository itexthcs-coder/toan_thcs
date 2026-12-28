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

def bt_dang7_p2_b1_c7_ds6(self):
    # Dạng 7: Phân tích và sắp xếp dãy 5 số gồm 0, 2 số thập phân âm, 1 phân số thập phân âm, 1 số dương
    ip = random.choice([4, 7, 9, 12])
    n1 = -(ip * 1000 + random.choice([125, 245, 318])) # e.g. -7,125
    n2 = -(ip * 10 + random.choice([6, 7, 8])) * 100   # e.g. -7,7
    n3_num = -(ip * 100 + random.choice([42, 48, 53])) # e.g. -742 / 100 = -7,42
    p1 = random.choice([14, 25, 36]) * 10              # e.g. 0,14

    s1 = _fmt_dec_int_p10(n1, 3)
    s2 = _fmt_dec_int_p10(n2, 3)
    s3 = _fmt_dec_int_p10(n3_num, 2)
    sp1 = _fmt_dec_int_p10(p1, 3)
    # Exact order: n2 < n3 < n1 < 0 < p1
    # Check: n2 <= -ip.6, n3 around -ip.42..-ip.53, n1 around -ip.125..-ip.318 -> always n2 < n3 < n1 < 0 < p1!

    noidungcauhoi = ('Cho dãy gồm năm số sau: $0$; $%s$; $\\dfrac{%s}{100}$; $%s$; $%s$. Xét tính đúng, sai của các khẳng định sau:' % (
        s1, n3_num, sp1, s2
    ))

    l1 = [
        ('\\True Số nhỏ nhất trong năm số đã cho là $%s$' % s2,
         'Đúng. Ta có $\\dfrac{%s}{100} = %s$. Trong các số âm $%s; %s; %s$, số $%s$ có số đối lớn nhất nên nhỏ nhất.' % (n3_num, s3, s2, s3, s1, s2)),
        ('Số nhỏ nhất trong năm số đã cho là $%s$' % s1,
         'Sai. Vì $%s > %s > %s$ nên $%s < %s < %s$, số nhỏ nhất là $%s$.' % (s2[1:], s3[1:], s1[1:], s2, s3, s1, s2))
    ]
    l2 = [
        ('\\True Khi sắp xếp theo thứ tự từ bé đến lớn, số đứng chính giữa (vị trí thứ ba) là $%s$' % s1,
         'Đúng. Thứ tự tăng dần là $%s < \\dfrac{%s}{100} < %s < 0 < %s$, nên số đứng thứ ba là $%s$.' % (s2, n3_num, s1, sp1, s1)),
        ('Khi sắp xếp theo thứ tự từ bé đến lớn, số đứng chính giữa (vị trí thứ ba) là $0$',
         'Sai. Có ba số âm nhỏ hơn $0$ là $%s$, $\\dfrac{%s}{100}$ và $%s$, nên $0$ đứng ở vị trí thứ tư.' % (s2, n3_num, s1))
    ]
    l3 = [
        ('\\True Sắp xếp năm số theo thứ tự từ lớn đến bé là: $%s;\\;0;\\;%s;\\;\\dfrac{%s}{100};\\;%s$' % (sp1, s1, n3_num, s2),
         'Đúng. Vì $%s > 0 > %s > %s > %s$.' % (sp1, s1, s3, s2)),
        ('Sắp xếp năm số theo thứ tự từ bé đến lớn là: $%s;\\;%s;\\;\\dfrac{%s}{100};\\;0;\\;%s$' % (s1, s2, n3_num, sp1),
         'Sai. Thứ tự từ bé đến lớn đúng phải là $%s;\\;\\dfrac{%s}{100};\\;%s;\\;0;\\;%s$.' % (s2, n3_num, s1, sp1))
    ]
    l4 = [
        ('\\True Giá trị $\\dfrac{%s}{100}$ lớn hơn $%s$ nhưng nhỏ hơn $%s$' % (n3_num, s2, s1),
         'Đúng. Ta có $\\dfrac{%s}{100} = %s$ và $%s < %s < %s$.' % (n3_num, s3, s2, s3, s1)),
        ('Giá trị $\\dfrac{%s}{100}$ nhỏ hơn $%s$' % (n3_num, s2),
         'Sai. Vì $%s < %s$ nên $%s > %s$.' % (s3[1:], s2[1:], s3, s2))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
