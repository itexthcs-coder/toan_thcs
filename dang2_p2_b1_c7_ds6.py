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

def bt_dang2_p2_b1_c7_ds6(self):
    # Dạng 2: Chuyển đổi bốn phân số thập phân sang số thập phân và xét số đối (mở rộng 7.1 & LT1)
    a = random.choice([19, 23, 37, 41, 53])  # / 10
    b = -random.choice([24, 36, 48, 62, 74]) # / 10 -> wait avoid /10 ending in 0
    c = -random.choice([125, 145, 215, 305]) # / 100
    d = -random.choice([27, 49, 63, 89])     # / 1000

    sa = _fmt_dec_int_p10(a, 1)
    sb = _fmt_dec_int_p10(b, 1)
    sc = _fmt_dec_int_p10(c, 2)
    sd = _fmt_dec_int_p10(d, 3)

    sa_opp = _fmt_dec_int_p10(-a, 1)
    sb_opp = _fmt_dec_int_p10(-b, 1)
    sc_opp = _fmt_dec_int_p10(-c, 2)
    sd_opp = _fmt_dec_int_p10(-d, 3)

    noidungcauhoi = ('Cho bốn phân số thập phân $\\dfrac{%s}{10}$; $\\dfrac{%s}{10}$; $\\dfrac{%s}{100}$; $\\dfrac{%s}{1\\,000}$. Xét tính đúng, sai của các khẳng định sau:' % (
        a, b, c, d
    ))

    l1 = [
        ('\\True Khi viết dưới dạng số thập phân, ta được các số lần lượt là $%s$; $%s$; $%s$; $%s$' % (sa, sb, sc, sd),
         'Đúng. $\\dfrac{%s}{10} = %s$; $\\dfrac{%s}{10} = %s$; $\\dfrac{%s}{100} = %s$; $\\dfrac{%s}{1\\,000} = %s$.' % (a, sa, b, sb, c, sc, d, sd)),
        ('Phân số thập phân $\\dfrac{%s}{100}$ viết dưới dạng số thập phân là $%s$' % (c, _fmt_dec_int_p10(c, 3)),
         'Sai. Vì mẫu là $100$ nên phần thập phân có $2$ chữ số: $\\dfrac{%s}{100} = %s$.' % (c, sc))
    ]
    l2 = [
        ('\\True Số đối của số thập phân ứng với $\\dfrac{%s}{1\\,000}$ là $%s$' % (d, sd_opp),
         'Đúng. $\\dfrac{%s}{1\\,000} = %s$ nên số đối của nó là $%s$.' % (d, sd, sd_opp)),
        ('Số đối của số thập phân ứng với $\\dfrac{%s}{1\\,000}$ là $%s$' % (d, _fmt_dec_int_p10(-d, 2)),
         'Sai. $\\dfrac{%s}{1\\,000} = %s$ nên số đối là $%s$.' % (d, sd, sd_opp))
    ]
    l3 = [
        ('\\True Tổng số các số thập phân âm viết được từ bốn phân số trên là $3$' ,
         'Đúng. Ba phân số có tử số âm viết được thành ba số thập phân âm là $%s$; $%s$; $%s$.' % (sb, sc, sd)),
        ('Trong bốn số thập phân viết được chỉ có $2$ số thập phân âm',
         'Sai. Có tới $3$ số thập phân âm là $%s$; $%s$; $%s$.' % (sb, sc, sd))
    ]
    l4 = [
        ('\\True Số đối của tất cả bốn số đã cho theo thứ tự lần lượt là $%s$; $%s$; $%s$; $%s$' % (sa_opp, sb_opp, sc_opp, sd_opp),
         'Đúng. Đổi dấu bốn số $%s$; $%s$; $%s$; $%s$ ta được $%s$; $%s$; $%s$; $%s$.' % (sa, sb, sc, sd, sa_opp, sb_opp, sc_opp, sd_opp)),
        ('Số đối của số ứng với $\\dfrac{%s}{10}$ là $%s$' % (b, _fmt_dec_int_p10(-b, 2)),
         'Sai. $\\dfrac{%s}{10} = %s$ nên số đối là $%s$.' % (b, sb, sb_opp))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
