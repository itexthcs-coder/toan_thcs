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

def bt_dang8_p2_b5_c6_ds6(self):
    # Dạng 8: Hoàn thiện dãy phân số bằng nhau (mở rộng Bài 6.44)
    while True:
        p = random.choice([3, 5, 7])
        q = random.choice([4, 6, 8, 9])
        if math.gcd(p, q) == 1:
            break
    k1 = random.choice([2, 3])
    k2 = random.choice([5, 7, 9])
    k3 = 2 * k1
    k4 = random.choice([4, 5])
    a0, b0 = -p * k1, q * k1
    c_den = q * k2
    ans1 = -p * k2
    c_num2 = -p * k3
    ans2 = q * k3
    c_num3 = p * k4
    ans3 = -q * k4

    noidungcauhoi = ('Cho dãy các phân số bằng nhau: $\\dfrac{%s}{%s} = \\dfrac{x}{%s} = \\dfrac{%s}{y} = \\dfrac{%s}{z}$ (với $x, y, z \\in \\mathbb{Z}$). Xét tính đúng, sai của các khẳng định sau:' % (
        a0, b0, c_den, c_num2, c_num3
    ))

    l1 = [
        ('\\True Phân số tối giản bằng các phân số trên (có mẫu dương) là $\\dfrac{-%s}{%s}$' % (p, q),
         'Đúng. Rút gọn cả tử và mẫu của $\\dfrac{%s}{%s}$ cho $%s$ được $\\dfrac{-%s}{%s}$.' % (a0, b0, k1, p, q)),
        ('Phân số tối giản bằng các phân số trên là $\\dfrac{%s}{%s}$' % (p, q),
         'Sai. Tử số âm và mẫu số dương nên phân số phải là số âm $\\dfrac{-%s}{%s}$.' % (p, q))
    ]
    l2 = [
        ('\\True Giá trị của số nguyên $x$ bằng $%s$' % ans1,
         'Đúng. Từ $\\dfrac{-%s}{%s} = \\dfrac{x}{%s}$ (nhân cả tử và mẫu với $%s$), suy ra $x = %s$.' % (p, q, c_den, k2, ans1)),
        ('Giá trị của số nguyên $x$ bằng $%s$' % (-ans1),
         'Sai. $x$ phải là số nguyên âm: $x = %s$.' % ans1)
    ]
    l3 = [
        ('\\True Giá trị của số nguyên $y$ bằng $%s$' % ans2,
         'Đúng. Vì $\\dfrac{%s}{%s} = \\dfrac{%s}{y}$ (nhân cả tử và mẫu với $2$), nên $y = %s$.' % (a0, b0, c_num2, ans2)),
        ('Giá trị của số nguyên $z$ bằng $%s$' % (-ans3),
         'Sai. Vì tử số $%s$ dương còn phân số ban đầu âm nên mẫu số $z$ phải âm: $z = %s$.' % (c_num3, ans3))
    ]
    l4 = [
        ('\\True Giá trị của tổng $x + y + z$ bằng $%s$' % (ans1 + ans2 + ans3),
         'Đúng. Ta có $x = %s, y = %s, z = %s$, nên $x + y + z = %s$.' % (ans1, ans2, ans3, ans1 + ans2 + ans3)),
        ('Tất cả ba số $x, y, z$ đều là số nguyên âm',
         'Sai. Trong ba số tìm được, $y = %s$ là số nguyên dương.' % ans2)
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
