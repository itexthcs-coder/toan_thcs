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

def bt_dang12_p2_b2_c7_ds6(self):
    # Dạng 12: Phân tích chuỗi phép tính ba bước trên sơ đồ (TikZ cố định tọa độ)
    x0 = -Fraction(random.choice([12, 16, 24]), 10)
    k1 = -Fraction(random.choice([15, 25]), 10)
    add_v = Fraction(random.choice([12, 24, 36]), 10)
    div_v = -Fraction(random.choice([4, 5, 8]), 10)

    x1 = x0 * k1
    x2 = x1 + add_v
    x3 = x2 / div_v

    sx0, sk1, sadd, sdiv = _fmt_dec(x0), _fmt_dec(k1), _fmt_dec(add_v), _fmt_dec(div_v)
    sx1, sx2, sx3 = _fmt_dec(x1), _fmt_dec(x2), _fmt_dec(x3)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (1.6,0.9) node[pos=.5] {$%s$};\n'
        '\\draw[line width=1pt, ->] (1.6,0.45) -- (3.3,0.45) node[midway, above=2pt] {$\\cdot (%s)$};\n'
        '\\draw[line width=1pt] (3.3,0) rectangle (4.7,0.9) node[pos=.5] {$A$};\n'
        '\\draw[line width=1pt, ->] (4.7,0.45) -- (6.3,0.45) node[midway, above=2pt] {$+ %s$};\n'
        '\\draw[line width=1pt] (6.3,0) rectangle (7.7,0.9) node[pos=.5] {$B$};\n'
        '\\draw[line width=1pt, ->] (7.7,0.45) -- (9.5,0.45) node[midway, above=2pt] {$: (%s)$};\n'
        '\\draw[line width=1pt] (9.5,0) rectangle (10.9,0.9) node[pos=.5] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sx0, sk1, sadd, sdiv)

    noidungcauhoi = ('Quan sát sơ đồ chuỗi phép tính ba bước dưới đây để xác định các số $A, B, C$. Xét tính đúng, sai của các khẳng định sau:\n%s' % tikz)
    l1 = [
        ('\\True Số thích hợp điền vào ô $A$ là $%s$' % sx1,
         'Đúng. $A = (%s) \\cdot (%s) = %s$.' % (sx0, sk1, sx1)),
        ('Số thích hợp điền vào ô $A$ là $-%s$' % sx1,
         'Sai. Hai số âm nhân nhau cho kết quả dương: $A = %s$.' % sx1)
    ]
    l2 = [
        ('\\True Số thích hợp điền vào ô $B$ là $%s$' % sx2,
         'Đúng. $B = A + %s = %s + %s = %s$.' % (sadd, sx1, sadd, sx2)),
        ('Số thích hợp điền vào ô $B$ là $%s$' % _fmt_dec(x1 - add_v),
         'Sai. Phải cộng thêm $%s$, nên $B = %s$.' % (sadd, sx2))
    ]
    l3 = [
        ('\\True Kết quả cuối cùng tại ô $C$ là một số âm bằng $%s$' % sx3,
         'Đúng. $C = %s : (%s) = %s < 0$.' % (sx2, sdiv, sx3)),
        ('Kết quả cuối cùng tại ô $C$ bằng $%s$' % _fmt_dec(-x3),
         'Sai. Vì $B > 0$ và số chia $%s < 0$ nên $C = %s < 0$.' % (sdiv, sx3))
    ]
    l4 = [
        ('\\True Sắp xếp ba số tìm được theo thứ tự tăng dần ta có $C < A < B$',
         'Đúng. Vì $%s < %s < %s$.' % (sx3, sx1, sx2)),
        ('Tổng $A + B$ nhỏ hơn $C$',
         'Sai. $A + B = %s > 0 > %s = C$.' % (_fmt_dec(x1 + x2), sx3))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
