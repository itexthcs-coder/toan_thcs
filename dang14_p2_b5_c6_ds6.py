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

def bt_dang14_p2_b5_c6_ds6(self):
    # Dạng 14: So sánh giá trị phân số và tính chất bất đẳng thức của hai bài toán phân số
    while True:
        f1 = Fraction(random.choice([2, 3, 4]), random.choice([5, 7]))
        f2 = Fraction(random.choice([3, 5]), random.choice([4, 6, 8]))
        N = f1.denominator * f2.denominator * random.choice([1, 2])
        if f1 < 1 and f2 < 1 and f1 != f2 and 20 <= N <= 90:
            break

    v1 = int(N * f1)
    v2 = int(N * f2)
    z1 = Fraction(N, 1) / f1
    z2 = Fraction(N, 1) / f2

    noidungcauhoi = ('Cho số $N = %s$ và hai phân số $%s$, $%s$. Xét tính đúng, sai của các khẳng định sau:' % (
        N, _fmt_frac(f1), _fmt_frac(f2)
    ))

    l1 = [
        ('\\True Tổng giá trị $\\left(%s \\text{ của } %s\\right) + \\left(%s \\text{ của } %s\\right)$ bằng $%s \\cdot \\left(%s + %s\\right) = %s$' % (
            _fmt_frac(f1), N, _fmt_frac(f2), N, N, _fmt_frac(f1), _fmt_frac(f2), _fmt_frac(Fraction(v1 + v2, 1))
        ),
         'Đúng. Áp dụng tính chất phân phối của phép nhân đối với phép cộng, ta được $%s + %s = %s$.' % (v1, v2, v1 + v2)),
        ('Giá trị của $%s$ của $%s$ lớn hơn $%s$' % (_fmt_frac(f1), N, N),
         'Sai. Vì $0 < %s < 1$ nên $%s \\cdot %s = %s < %s$.' % (_fmt_frac(f1), N, _fmt_frac(f1), v1, N))
    ]
    l2 = [
        ('\\True Số mà $%s$ của nó bằng $%s$ là $%s$, và lớn hơn $%s$' % (_fmt_frac(f1), N, _fmt_frac(z1), N),
         'Đúng. Số đó là $%s : %s = %s > %s$.' % (N, _fmt_frac(f1), _fmt_frac(z1), N)),
        ('Số mà $%s$ của nó bằng $%s$ nhỏ hơn $%s$' % (_fmt_frac(f2), N, N),
         'Sai. Vì $0 < %s < 1$ nên $%s : %s = %s > %s$.' % (_fmt_frac(f2), N, _fmt_frac(f2), _fmt_frac(z2), N))
    ]
    sym_f = '>' if f1 > f2 else '<'
    sym_z = '<' if f1 > f2 else '>'
    l3 = [
        ('\\True Vì $%s %s %s$ nên giá trị $%s$ của $%s$ %s giá trị $%s$ của $%s$' % (
            _fmt_frac(f1), sym_f, _fmt_frac(f2), _fmt_frac(f1), N, 'lớn hơn' if f1 > f2 else 'nhỏ hơn', _fmt_frac(f2), N
        ),
         'Đúng. Ta có $%s %s %s$.' % (v1, sym_f, v2)),
        ('Nếu $%s$ của số $A$ bằng $%s$ của số $B$ (cùng bằng $%s$) thì $A %s B$' % (_fmt_frac(f1), _fmt_frac(f2), N, sym_f),
         'Sai. Ta có $A = %s$ và $B = %s$, nên $A %s B$.' % (_fmt_frac(z1), _fmt_frac(z2), sym_z))
    ]
    l4 = [
        ('\\True Tích của số biết $%s$ của nó bằng $%s$ với phân số $%s$ bằng đúng $%s$' % (_fmt_frac(f1), N, _fmt_frac(f1), N),
         'Đúng. Theo định nghĩa phép chia và phép nhân: $\\left(%s : %s\\right) \\cdot %s = %s$.' % (N, _fmt_frac(f1), _fmt_frac(f1), N)),
        ('Hiệu giữa $\\left(%s \\text{ của } %s\\right)$ và $\\left(%s \\text{ của } %s\\right)$ bằng $0$' % (_fmt_frac(f1), N, _fmt_frac(f2), N),
         'Sai. Hiệu hai giá trị là $%s - %s = %s \\neq 0$.' % (v1, v2, v1 - v2))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
