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

def _pick_distinct_distractors(ans_frac, candidates, fmt_fn):
    ans_val = Fraction(ans_frac)
    ans_str = fmt_fn(ans_val)
    seen_vals = {ans_val}
    chosen = []
    for cand in candidates:
        c_val = Fraction(cand)
        if c_val not in seen_vals:
            seen_vals.add(c_val)
            chosen.append('$%s$' % fmt_fn(c_val))
        if len(chosen) == 3:
            break
    offset = 1
    while len(chosen) < 3:
        c_val = ans_val + Fraction(offset, ans_val.denominator if ans_val.denominator > 1 else 2)
        if c_val not in seen_vals:
            seen_vals.add(c_val)
            chosen.append('$%s$' % fmt_fn(c_val))
        offset += 1
    return ('$%s$' % ans_str), chosen

def bt_dang7_p1_b4_c6_ds6(self):
    # Dạng 7: Nhận biết các tính chất của phép nhân phân số
    f1 = Fraction(random.choice([-3, -2, 2, 3]), random.choice([5, 7]))
    f2 = Fraction(random.choice([2, 3, 4]), random.choice([5, 9, 11]))
    f3 = Fraction(random.choice([1, 2, 3]), random.choice([7, 11, 13]))
    while f1 == f2 or f2 == f3 or f1 == f3:
        f2 = Fraction(random.choice([2, 3, 4]), random.choice([5, 9, 11]))
        f3 = Fraction(random.choice([1, 2, 3]), random.choice([7, 11, 13]))

    t1, t2, t3 = _fmt_frac(f1), _fmt_frac(f2), _fmt_frac(f3)
    prop = random.choice(['giaohoan', 'kethop', 'nhan1', 'phanphoi'])
    if prop == 'giaohoan':
        ten = 'tính chất giao hoán'
        da = '$%s \\cdot %s = %s \\cdot %s$' % (t1, t2, t2, t1)
        ds = [
            '$%s \\cdot %s = -%s \\cdot %s$' % (t1, t2, t2, t1),
            '$%s \\cdot %s = \\dfrac{%s}{%s}$' % (t1, t2, f1.numerator + f2.numerator, f1.denominator + f2.denominator),
            '$%s : %s = %s : %s$' % (t1, t2, t2, t1)
        ]
        gt = 'Khi đổi chỗ các phân số trong một tích thì tích không thay đổi: $\\dfrac{a}{b} \\cdot \\dfrac{c}{d} = \\dfrac{c}{d} \\cdot \\dfrac{a}{b}$.'
    elif prop == 'kethop':
        ten = 'tính chất kết hợp'
        da = '$\\left(%s \\cdot %s\\right) \\cdot %s = %s \\cdot \\left(%s \\cdot %s\\right)$' % (t1, t2, t3, t1, t2, t3)
        ds = [
            '$\\left(%s \\cdot %s\\right) \\cdot %s = \\left(%s + %s\\right) \\cdot %s$' % (t1, t2, t3, t1, t2, t3),
            '$\\left(%s : %s\\right) : %s = %s : \\left(%s : %s\\right)$' % (t1, t2, t3, t1, t2, t3),
            '$\\left(%s \\cdot %s\\right) + %s = %s \\cdot \\left(%s + %s\\right)$' % (t1, t2, t3, t1, t2, t3)
        ]
        gt = 'Muốn nhân một tích hai phân số với phân số thứ ba, ta có thể nhân phân số thứ nhất với tích của phân số thứ hai và phân số thứ ba.'
    elif prop == 'nhan1':
        ten = 'tính chất nhân với số $1$'
        da = '$%s \\cdot 1 = 1 \\cdot %s = %s$' % (t1, t1, t1)
        ds = [
            '$%s \\cdot 1 = 1$' % t1,
            '$%s \\cdot 1 = %s$' % (t1, _fmt_frac(-f1)),
            '$%s \\cdot 0 = %s$' % (t1, t1)
        ]
        gt = 'Mọi phân số nhân với $1$ đều bằng chính nó: $\\dfrac{a}{b} \\cdot 1 = 1 \\cdot \\dfrac{a}{b} = \\dfrac{a}{b}$.'
    else:
        ten = 'tính chất phân phối của phép nhân đối với phép cộng'
        da = '$%s \\cdot \\left(%s + %s\\right) = %s \\cdot %s + %s \\cdot %s$' % (t1, t2, t3, t1, t2, t1, t3)
        ds = [
            '$%s \\cdot \\left(%s + %s\\right) = %s \\cdot %s + %s$' % (t1, t2, t3, t1, t2, t3),
            '$%s + \\left(%s \\cdot %s\\right) = \\left(%s + %s\\right) \\cdot \\left(%s + %s\\right)$' % (t1, t2, t3, t1, t2, t1, t3),
            '$%s \\cdot \\left(%s + %s\\right) = %s \\cdot %s \\cdot %s$' % (t1, t2, t3, t1, t2, t3)
        ]
        gt = 'Muốn nhân một phân số với một tổng, ta có thể nhân phân số đó với từng số hạng của tổng rồi cộng các kết quả lại.'

    list_1 = ['\\True ' + da] + ds
    random.shuffle(list_1)

    noidungcauhoi = ('Đẳng thức nào sau đây minh họa đúng %s của phép nhân phân số?' % ten)
    loigiai = ('%s\\\\Do đó đẳng thức đúng là %s.' % (gt, da))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
