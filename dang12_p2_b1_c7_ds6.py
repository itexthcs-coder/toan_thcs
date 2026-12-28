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

def bt_dang12_p2_b1_c7_ds6(self):
    # Dạng 12: Lập các số thập phân âm từ ba chữ số khác 0 cho trước (dạng -x,yz và -xy,z)
    digs = sorted(random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 3))
    d1, d2, d3 = digs # d1 < d2 < d3
    # Numbers with 3 distinct digits after '-':
    # Form -a,bc -> 6 numbers; Form -ab,c -> 6 numbers -> total 12 numbers!
    # Largest negative (closest to 0) = smallest positive -> -d1,d2 d3
    # Smallest negative (furthest from 0) = largest positive -> -d3 d2,d1
    s_max = '-%s,%s%s' % (d1, d2, d3)
    s_min = '-%s%s,%s' % (d3, d2, d1)
    s_mid1 = '-%s,%s%s' % (d1, d3, d2) # second largest negative (next to s_max)

    noidungcauhoi = ('Từ ba thẻ chữ số $%s$, $%s$, $%s$ (mỗi chữ số dùng đúng một lần), xét tất cả các số thập phân âm có dạng $-\\overline{a,bc}$ hoặc $-\\overline{ab,c}$. Xét tính đúng, sai của các khẳng định sau:' % (
        d1, d2, d3
    ))

    l1 = [
        ('\\True Có tất cả $12$ số thập phân âm thỏa mãn đề bài',
         'Đúng. Có $6$ số dạng $-\\overline{a,bc}$ và $6$ số dạng $-\\overline{ab,c}$, tổng cộng $12$ số.'),
        ('Chỉ lập được tất cả $6$ số thập phân âm thỏa mãn đề bài',
         'Sai. Ngoài $6$ số có phần nguyên một chữ số ($-\\overline{a,bc}$), còn có $6$ số có phần nguyên hai chữ số ($-\\overline{ab,c}$).')
    ]
    l2 = [
        ('\\True Số thập phân âm lớn nhất lập được là $%s$' % s_max,
         'Đúng. Số âm lớn nhất ứng với số đối dương nhỏ nhất có thể lập là $%s,%s%s$, nên số cần tìm là $%s$.' % (d1, d2, d3, s_max)),
        ('Số thập phân âm lớn nhất lập được là $%s$' % s_mid1,
         'Sai. Vì $%s,%s%s < %s,%s%s$ nên $%s > %s$.' % (d1, d2, d3, d1, d3, d2, s_max, s_mid1))
    ]
    l3 = [
        ('\\True Số thập phân âm nhỏ nhất lập được là $%s$' % s_min,
         'Đúng. Số âm nhỏ nhất ứng với số đối dương lớn nhất là $%s%s,%s$, do đó số nhỏ nhất là $%s$.' % (d3, d2, d1, s_min)),
        ('Số thập phân âm nhỏ nhất lập được là $-%s,%s%s$' % (d3, d2, d1),
         'Sai. Số $-%s%s,%s$ có phần nguyên lớn hơn nhiều so với $-%s,%s%s$, nên $%s < -%s,%s%s$.' % (d3, d2, d1, d3, d2, d1, s_min, d3, d2, d1))
    ]
    l4 = [
        ('\\True Mọi số có dạng $-\\overline{a,bc}$ lập được đều lớn hơn mọi số có dạng $-\\overline{ab,c}$ lập được',
         'Đúng. Vì phần nguyên $a < 10 \\le \\overline{ab}$ nên mọi số đối dương $\\overline{a,bc} < \\overline{ab,c}$, suy ra $-\\overline{a,bc} > -\\overline{ab,c}$.'),
        ('Số $-%s,%s%s$ nhỏ hơn số $-%s%s,%s$' % (d3, d1, d2, d1, d2, d3),
         'Sai. Vì $%s,%s%s < %s%s,%s$ nên $-%s,%s%s > -%s%s,%s$.' % (d3, d1, d2, d1, d2, d3, d3, d1, d2, d1, d2, d3))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
