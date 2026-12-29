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

def _fmt_dec(d):
    s = format(d, 'f')
    if '.' in s:
        ip, fp = s.split('.')
        fp = fp.rstrip('0')
        if not fp:
            s = ip
        else:
            s = ip + '.' + fp
    if s == '-0':
        s = '0'
    neg = s.startswith('-')
    body = s[1:] if neg else s
    if '.' in body:
        ip, fp = body.split('.')
    else:
        ip, fp = body, ''
    if len(ip) >= 4:
        ip = '{:,}'.format(int(ip)).replace(',', '\\,')
    res = ('-' if neg else '') + ip + (',' + fp if fp else '')
    return res

def _fmt_dec_keep_zero(d, places):
    q = Decimal('1') if places == 0 else Decimal('0.' + '0' * (places - 1) + '1')
    neg = d < 0
    r = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if r == 0:
        neg = False
    s = format(r, 'f')
    if '.' in s:
        ip, fp = s.split('.')
    else:
        ip, fp = s, ''
    if len(ip) >= 4:
        ip = '{:,}'.format(int(ip)).replace(',', '\\,')
    return ('-' if neg else '') + ip + (',' + fp if fp else '')

def _round_dec_half_up(d, q_str):
    q = Decimal(q_str)
    neg = d < 0
    r = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if r == 0:
        return Decimal('0')
    return -r if neg else r

def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang20_p1_b3_c7_ds6(self):
    # Dạng 20: Đọc điểm M trên trục số (TikZ cố định tọa độ) rồi làm tròn đến hàng đơn vị
    # Fixed axis x=0..9 (15 intervals of 0.6 cm; 5 subticks per 1 unit -> each subtick = 0.2)
    # Fixed M at i=2 -> 2 subticks past left anchor -> value = anchor + 0,4!
    # Wait: vary anchor so value of M is anchor + 0,4 OR vary M among fixed tick labels?
    # Keeping ALL coordinates fixed: M is at i=2 (x = 1.2). Leftmost major tick (x=0) has label L in {-3, -2, -1, 1} ->
    # Wait: if L = -3, ticks are -3, -2, -1, 0 -> M is at -2,6 -> rounds to -3!
    # If L = -2, ticks are -2, -1, 0, 1 -> M is at -1,6 -> rounds to -2!
    # If L = -1, ticks are -1, 0, 1, 2 -> M is at -0,6 -> rounds to -1!
    # Wait: what if M is at i=8 instead of i=2 when needed? No, keeping ALL coordinates fixed: let's place M at i=13 (x=7.8 -> L+2,6) OR keep M at i=2 (x=1.2) and vary L in [-4, -3, -2, -1]!
    # Better: M at i=2 (x=1.2, M = L + 0.4) -> Wait L=-2 -> -1.6 (rounds to -2), L=-3 -> -2.6 (rounds to -3), L=-1 -> -0.6 (rounds to -1), L=0 -> 0.4 (rounds to 0)!
    L = random.choice([-3, -2, -1, 0])
    val_M = Decimal(L) + Decimal('0.4')
    ans = _round_dec_half_up(val_M, '1')
    s_M, s_ans = _fmt_dec(val_M), _fmt_dec(ans)

    subticks = '\n'.join(
        '\\draw[line width=1pt] (%s,-0.07) -- (%s,0.07);' % (round(i * 0.6, 2), round(i * 0.6, 2))
        for i in range(16)
    )
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-0.4,0) -- (9.8,0);\n'
        '%s\n'
        '\\draw[line width=1pt] (0,-0.16) -- (0,0.16) node[below=10pt] {$%s$};\n'
        '\\draw[line width=1pt] (3,-0.16) -- (3,0.16) node[below=10pt] {$%s$};\n'
        '\\draw[line width=1pt] (6,-0.16) -- (6,0.16) node[below=10pt] {$%s$};\n'
        '\\draw[line width=1pt] (9,-0.16) -- (9,0.16) node[below=10pt] {$%s$};\n'
        '\\fill (1.2,0) circle (1.5pt) node[above=5pt] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (subticks, L, L + 1, L + 2, L + 3)

    da = '$%s$' % s_ans
    cands = [Decimal(L), Decimal(L - 1), Decimal(L + 1), Decimal(L + 2), -ans if ans != 0 else Decimal('2')]
    ds = []
    for c in cands:
        cand = '$%s$' % _fmt_dec(c)
        if cand != da and cand not in ds:
            ds.append(cand)
        if len(ds) == 3:
            break

    noidungcauhoi = ('Trên trục số dưới đây (mỗi đơn vị được chia thành $5$ khoảng nhỏ bằng nhau), điểm $M$ biểu diễn một số thập phân. Khi làm tròn số đó đến hàng đơn vị, ta được kết quả là\n%s' % tikz)
    loigiai = ('Mỗi khoảng chia nhỏ ứng với $0,2$ đơn vị. Điểm $M$ nằm bên phải điểm $%s$ đúng $2$ khoảng chia nhỏ nên $M$ biểu diễn số $%s$.\\\\Làm tròn $%s$ đến hàng đơn vị ta được $%s$.' % (
        L, s_M, s_M, s_ans
    ))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
