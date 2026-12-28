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

def bt_dang14_p2_b1_c7_ds6(self):
    # Dạng 14: Rút gọn hai phân số có mẫu chứa thừa số khác 2, 5 rồi đưa về phân số thập phân để so sánh
    # frac A = -(m1*k1)/(25*k1) or -(m1*k1)/(20*k1); frac B = -(m2*k2)/(15*k2) -> wait 15=3*5 so m2 not div by 3! Wait: if den = 15, only reduces to /5 if num div by 3!
    # So pick A = -(n1 * 3) / (5 * 3) = -n1/5 (e.g. -6/15 -> -2/5 = -4/10 = -0.4, or -12/15 = -4/5 = -0.8)
    # Wait: use -(n1 * k1) / (5 * k1) with k1 in [3, 7] and n1 coprime to 5! -> -2n1/10
    # And B = -(n2 * k2) / (20 * k2) with k2 in [3, 7] and n2 coprime to 20 -> -(5*n2)/100
    k1 = random.choice([3, 7])
    n1 = random.choice([2, 3, 4, 6, 7]) # not mult of 5
    numA, denA = -n1 * k1, 5 * k1
    vA100 = -n1 * 20

    k2 = random.choice([3, 9])
    n2 = random.choice([7, 9, 11, 13, 17]) # coprime to 20
    numB, denB = -n2 * k2, 20 * k2
    vB100 = -n2 * 5
    while vA100 == vB100:
        n2 = random.choice([7, 9, 11, 13, 17, 19])
        numB, denB = -n2 * k2, 20 * k2
        vB100 = -n2 * 5

    sA = _fmt_dec_int_p10(vA100, 2)
    sB = _fmt_dec_int_p10(vB100, 2)
    sym = '<' if vA100 < vB100 else '>'
    opp_sym = '>' if sym == '<' else '<'

    noidungcauhoi = ('Cho hai phân số $M = \\dfrac{%s}{%s}$ và $N = \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (
        numA, denA, numB, denB
    ))

    l1 = [
        ('\\True Sau khi rút gọn, phân số $M$ viết được thành số thập phân $%s$' % sA,
         'Đúng. Rút gọn $M = \\dfrac{-%s}{5} = \\dfrac{-%s}{10} = %s$.' % (n1, 2 * n1, sA)),
        ('Phân số $M$ không thể viết được thành phân số thập phân vì mẫu số $%s$ chia hết cho $%s$' % (denA, k1),
         'Sai. Tử số cũng chia hết cho $%s$, nên rút gọn còn $M = \\dfrac{-%s}{5} = %s$.' % (k1, n1, sA))
    ]
    l2 = [
        ('\\True Phân số $N$ viết được thành phân số thập phân $\\dfrac{%s}{100}$ và bằng $%s$' % (vB100, sB),
         'Đúng. Rút gọn $N = \\dfrac{-%s}{20} = \\dfrac{%s}{100} = %s$.' % (n2, vB100, sB)),
        ('Phân số $N$ viết dưới dạng số thập phân là $%s$' % _fmt_dec_int_p10(vB100 // 5 * 2, 1),
         'Sai. Ta có $N = \\dfrac{-%s}{20} = \\dfrac{%s}{100} = %s$.' % (n2, vB100, sB))
    ]
    l3 = [
        ('\\True So sánh hai phân số ban đầu, ta có $M %s N$' % sym,
         'Đúng. Vì $%s %s %s$ nên $M %s N$.' % (sA, sym, sB, sym)),
        ('So sánh hai phân số ban đầu, ta có $M %s N$' % opp_sym,
         'Sai. Quy về số thập phân ta có $M = %s %s %s = N$.' % (sA, sym, sB))
    ]
    l4 = [
        ('\\True Số đối của $M$ và $N$ lần lượt là $%s$ và $%s$' % (sA[1:], sB[1:]),
         'Đúng. Số đối của $%s$ là $%s$ và số đối của $%s$ là $%s$.' % (sA, sA[1:], sB, sB[1:])),
        ('Số đối của $M$ nhỏ hơn số đối của $N$' if sym == '<' else 'Số đối của $M$ lớn hơn số đối của $N$',
         'Sai. Vì $M %s N$ (đều âm) nên đảo dấu cho $-M %s -N$.' % (sym, opp_sym))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
