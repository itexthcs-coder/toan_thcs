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


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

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

def bt_dang19_p2_b4_c6_ds6(self):
    # Dạng 19 (Ứng dụng): Bài toán tỉ lệ học sinh lớp học theo hai điều kiện (dạng 6.33)
    while True:
        b = random.choice([3, 4, 5])
        d = random.choice([2, 3, 4])
        a = random.choice([i for i in range(1, b) if math.gcd(i, b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        N = b * d * random.choice([2, 3])
        if 24 <= N <= 60:
            break

    f_math = Fraction(a, b)
    f_cond = Fraction(c, d)
    f_both = f_math * f_cond
    f_only_math = f_math - f_both
    num_math = int(N * f_math)
    num_both = int(N * f_both)
    num_only_math = int(N * f_only_math)

    noidungcauhoi = ('Lớp 6A có $%s$ học sinh. Số học sinh thích môn Toán chiếm $%s$ số học sinh cả lớp. Trong số các học sinh thích môn Toán, có $%s$ số học sinh thích thêm môn Ngữ văn. Xét tính đúng, sai của các khẳng định sau:' % (
        N, _fmt_frac(f_math), _fmt_frac(f_cond)
    ))

    l1 = [
        ('\\True Số học sinh thích môn Toán của lớp 6A là $%s$ học sinh' % num_math,
         'Đúng. Số học sinh thích môn Toán là $%s \\cdot %s = %s$ (học sinh).' % (N, _fmt_frac(f_math), num_math)),
        ('Số học sinh thích môn Toán của lớp 6A là $%s$ học sinh' % (num_math + 2),
         'Sai. Số học sinh thích môn Toán là $%s \\cdot %s = %s$ (học sinh).' % (N, _fmt_frac(f_math), num_math))
    ]
    l2 = [
        ('\\True Số học sinh thích cả hai môn Toán và Ngữ văn chiếm $%s$ số học sinh cả lớp' % _fmt_frac(f_both),
         'Đúng. Phân số chỉ số học sinh thích cả hai môn so với cả lớp là $%s \\cdot %s = %s$.' % (_fmt_frac(f_math), _fmt_frac(f_cond), _fmt_frac(f_both))),
        ('Số học sinh thích cả hai môn Toán và Ngữ văn chiếm $%s$ số học sinh cả lớp' % _fmt_frac(f_math + f_cond),
         'Sai. Phải lấy $%s$ nhân với $%s$, được phân số $%s$.' % (_fmt_frac(f_math), _fmt_frac(f_cond), _fmt_frac(f_both)))
    ]
    l3 = [
        ('\\True Lớp 6A có đúng $%s$ học sinh thích cả hai môn Toán và Ngữ văn' % num_both,
         'Đúng. Số học sinh thích cả hai môn là $%s \\cdot %s = %s$ (học sinh).' % (N, _fmt_frac(f_both), num_both)),
        ('Lớp 6A có $%s$ học sinh thích cả hai môn Toán và Ngữ văn' % (num_both + 1),
         'Sai. Số học sinh thích cả hai môn là $%s \\cdot %s = %s$ (học sinh).' % (num_math, _fmt_frac(f_cond), num_both))
    ]
    l4 = [
        ('\\True Số học sinh thích môn Toán nhưng không thích môn Ngữ văn là $%s$ học sinh' % num_only_math,
         'Đúng. Số học sinh đó là $%s - %s = %s$ (học sinh), chiếm $%s$ số học sinh cả lớp.' % (num_math, num_both, num_only_math, _fmt_frac(f_only_math))),
        ('Số học sinh không thích môn Toán ít hơn số học sinh thích môn Toán' if (N - num_math) > num_math else 'Số học sinh không thích môn Toán bằng một nửa cả lớp',
         'Sai. Có $%s - %s = %s$ học sinh không thích môn Toán.' % (N, num_math, N - num_math))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
