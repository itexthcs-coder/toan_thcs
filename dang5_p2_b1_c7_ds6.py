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

def bt_dang5_p2_b1_c7_ds6(self):
    # Dạng 5: Phân tích số đối, lỗi sai chữ số 0 sau dấu phẩy và so sánh hai số đối
    k1 = random.choice([3, 4, 6, 7, 8])  # -0,0k1 vs -0,k1
    k2 = random.choice([12, 24, 35, 46]) # x = k2 / 10 -> e.g. 1,2 vs 2,4
    a_val = Fraction(-k1, 100)
    b_val = Fraction(-k1, 10)
    c_val = Fraction(k2, 10)

    sa = _fmt_dec_int_p10(-k1, 2)
    sa_opp = _fmt_dec_int_p10(k1, 2)
    sb = _fmt_dec_int_p10(-k1, 1)
    sb_opp = _fmt_dec_int_p10(k1, 1)
    sc = _fmt_dec_int_p10(k2, 1)
    sc_opp = _fmt_dec_int_p10(-k2, 1)

    noidungcauhoi = ('Cho ba số thập phân $x = %s$; $y = %s$ và $z = %s$. Xét tính đúng, sai của các khẳng định sau:' % (sa, sb, sc))

    l1 = [
        ('\\True Số đối của $x$ là $%s$, không phải $%s$' % (sa_opp, sb_opp),
         'Đúng. Số đối của $%s$ giữ nguyên phần chữ số và chỉ đổi dấu thành $%s$.' % (sa, sa_opp)),
        ('Hai số $x = %s$ và $y = %s$ là hai số đối nhau' % (sa, sb),
         'Sai. $x$ và $y$ đều là số âm và không cùng khoảng cách đến $0$, nên không phải hai số đối nhau.')
    ]
    l2 = [
        ('\\True Số đối của $z$ là $%s$ và số đối của $%s$ lại chính là $z$' % (sc_opp, sc_opp),
         'Đúng. Hai số $%s$ và $%s$ là hai số đối nhau.' % (sc, sc_opp)),
        ('Số đối của số đối của $z$ là $%s$' % sc_opp,
         'Sai. Số đối của $%s$ là $%s$, số đối của $%s$ trở lại chính là $z = %s$.' % (sc, sc_opp, sc_opp, sc))
    ]
    l3 = [
        ('\\True So sánh hai số đối của $x$ và $y$, ta có $%s < %s$' % (sa_opp, sb_opp),
         'Đúng. Hai số đối là $%s$ và $%s$, mà $%s < %s$.' % (sa_opp, sb_opp, sa_opp, sb_opp)),
        ('So sánh $x$ và $y$, ta có $x < y$',
         'Sai. Vì $%s < %s$ nên đổi dấu bất đẳng thức ta được $-%s > -%s$, tức là $x > y$.' % (sa_opp, sb_opp, sa_opp, sb_opp))
    ]
    l4 = [
        ('\\True Trong các số $x$, $y$, số đối của $z$, số nhỏ nhất là $%s$' % sc_opp,
         'Đúng. Ba số âm là $x = %s$, $y = %s$, $-z = %s$. Vì $%s > %s > %s$ nên $-z = %s$ nhỏ nhất.' % (sa, sb, sc_opp, sc, sb_opp, sa_opp, sc_opp)),
        ('Trong các số $x$, $y$, số đối của $z$, số nhỏ nhất là $%s$' % sb,
         'Sai. Vì $%s > %s$ nên $-%s < -%s$, suy ra $%s$ nhỏ hơn $%s$.' % (sc, sb_opp, sc, sb_opp, sc_opp, sb))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
