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

def bt_dang15_p2_b2_c7_ds6(self):
    # Dạng 15: Tìm các số nguyên n nằm giữa hai biểu thức thập phân âm/dương
    # Left = a * b - c (around -4,25..-6,75); Right = d : e + f (around 1,2..3,4)
    a = -Fraction(random.choice([15, 25]), 10)
    b = Fraction(random.choice([16, 22, 24]), 10)
    c = Fraction(random.choice([12, 18]), 10)
    L = a * b - c

    d = Fraction(random.choice([12, 18, 24]), 10)
    e = Fraction(random.choice([5, 6, 8]), 10)
    f = Fraction(random.choice([2, 5]), 10)
    R = d / e + f

    sL, sR = _fmt_dec(L), _fmt_dec(R)
    ints = [k for k in range(-20, 20) if L < k < R]
    min_i, max_i, cnt_i = min(ints), max(ints), len(ints)
    sum_i = sum(ints)

    noidungcauhoi = ('Xét các số nguyên $n$ thỏa mãn $(%s) \\cdot %s - %s < n < %s : %s + %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(d), _fmt_dec(e), _fmt_dec(f)
    ))
    l1 = [
        ('\\True Vế trái có giá trị bằng $%s$ và vế phải có giá trị bằng $%s$' % (sL, sR),
         'Đúng. $(%s) \\cdot %s - %s = %s - %s = %s$; $%s : %s + %s = %s + %s = %s$.' % (
             _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(a * b), _fmt_dec(c), sL,
             _fmt_dec(d), _fmt_dec(e), _fmt_dec(f), _fmt_dec(d / e), _fmt_dec(f), sR
         )),
        ('Vế trái có giá trị bằng $%s$' % _fmt_dec(a * (b - c)),
         'Sai. Thực hiện phép nhân trước phép trừ: vế trái bằng $%s$.' % sL)
    ]
    l2 = [
        ('\\True Số nguyên $n$ nhỏ nhất và lớn nhất thỏa mãn bất đẳng thức lần lượt là $%s$ và $%s$' % (min_i, max_i),
         'Đúng. Vì $%s < n < %s$ nên $n \\in \\{%s\\}$, suy ra nhỏ nhất là $%s$ và lớn nhất là $%s$.' % (sL, sR, ';\\;'.join(str(v) for v in ints), min_i, max_i)),
        ('Số nguyên $n$ nhỏ nhất thỏa mãn điều kiện là $%s$' % (min_i - 1),
         'Sai. Vì $%s < %s$ nên $%s$ không thỏa mãn.' % (min_i - 1, sL, min_i - 1))
    ]
    l3 = [
        ('\\True Có tất cả $%s$ số nguyên $n$ thỏa mãn điều kiện đã cho' % cnt_i,
         'Đúng. Từ $%s$ đến $%s$ có $%s - (%s) + 1 = %s$ số nguyên.' % (min_i, max_i, max_i, min_i, cnt_i)),
        ('Có tất cả $%s$ số nguyên $n$ thỏa mãn điều kiện đã cho' % (cnt_i - 1),
         'Sai. Đếm đủ cả số $0$ ta được $%s$ số nguyên.' % cnt_i)
    ]
    l4 = [
        ('\\True Tổng tất cả các số nguyên $n$ tìm được bằng $%s$' % sum_i,
         'Đúng. Tổng các số nguyên từ $%s$ đến $%s$ là $%s$.' % (min_i, max_i, sum_i)),
        ('Tổng tất cả các số nguyên $n$ tìm được là một số dương',
         'Sai. Tổng các số nguyên tìm được bằng $%s < 0$.' % sum_i)
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
