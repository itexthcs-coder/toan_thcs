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

def bt_dang18_p2_b1_c7_ds6(self):
    # Dạng 18 (Thực tế): Độ cao và độ sâu so với mực nước biển (TikZ trục đứng mực nước biển cố định)
    # Fixed TikZ vertical profile: sea level at y = 2.0, A (chim/máy bay) at y = 3.5, B (tàu) at y = 2.0 (0m),
    # C (thợ lặn) at y = 1.2, D (tàu ngầm) at y = 0.4.
    hA = random.choice([125, 154, 182])      # +12,5 .. +18,2 m
    dC = -random.choice([84, 96, 108])      # -8,4 .. -10,8 m
    dD = -random.choice([1825, 2245, 2565]) # /100 -> -18,25 .. -25,65 m

    sA = _fmt_dec_int_p10(hA, 1)
    sC = _fmt_dec_int_p10(dC, 1)
    sD = _fmt_dec_int_p10(dD, 2)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,4.2);\n'
        '\\draw[line width=1pt, dashed] (0,2) -- (3.8,2);\n'
        '\\draw[line width=1pt] (-0.15,2) -- (0.15,2);\n'
        '\\node[left=4pt] at (-0.15,2) {$0$};\n'
        '\\fill (1.8,3.4) circle (1.5pt) node[right=4pt] {$A$ (Hải âu: $+%s\\text{ m}$)};\n'
        '\\fill (1.8,2) circle (1.5pt) node[above right=2pt] {$B$ (Mặt biển: $0\\text{ m}$)};\n'
        '\\fill (1.8,1.2) circle (1.5pt) node[right=4pt] {$C$ (Thợ lặn: $%s\\text{ m}$)};\n'
        '\\fill (1.8,0.4) circle (1.5pt) node[right=4pt] {$D$ (Tàu ngầm: $%s\\text{ m}$)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sA, sC, sD)

    noidungcauhoi = ('Quy ước mực nước biển có độ cao $0\\text{ m}$, vị trí dưới mực nước biển biểu diễn bằng số thập phân âm. Quan sát sơ đồ vị trí của $A, B, C, D$ sau và xét tính đúng, sai của các khẳng định:\n%s' % tikz)

    l1 = [
        ('\\True Hai vị trí dưới mực nước biển có độ cao biểu diễn bằng số thập phân âm là thợ lặn $C$ ($%s\\text{ m}$) và tàu ngầm $D$ ($%s\\text{ m}$)' % (sC, sD),
         'Đúng. Điểm $C$ và $D$ nằm dưới vạch $0\\text{ m}$ nên đều có độ cao âm.'),
        ('Chỉ có tàu ngầm $D$ nằm dưới mực nước biển',
         'Sai. Thợ lặn $C$ có độ cao $%s\\text{ m} < 0$ nên cũng nằm dưới mực nước biển.' % sC)
    ]
    l2 = [
        ('\\True Độ cao của tàu ngầm $D$ thấp hơn độ cao của thợ lặn $C$',
         'Đúng. Vì $%s > %s$ nên $%s < %s$, tức là $D$ ở sâu hơn (độ cao thấp hơn) $C$.' % (sD[1:], sC[1:], sD, sC)),
        ('Độ cao của tàu ngầm $D$ lớn hơn độ cao của thợ lặn $C$',
         'Sai. $%s < %s$ nên $D$ có độ cao nhỏ hơn $C$.' % (sD, sC))
    ]
    l3 = [
        ('\\True Độ cao của tàu ngầm $D$ viết dưới dạng phân số thập phân là $\\dfrac{%s}{100}\\text{ m}$' % dD,
         'Đúng. Số $%s$ có $2$ chữ số ở phần thập phân nên $%s = \\dfrac{%s}{100}$.' % (sD, sD, dD)),
        ('Độ cao của tàu ngầm $D$ viết dưới dạng phân số thập phân là $\\dfrac{%s}{10}\\text{ m}$' % dD,
         'Sai. Mẫu số thập phân phải là $100$, không phải $10$.')
    ]
    l4 = [
        ('\\True Sắp xếp độ cao bốn vị trí theo thứ tự từ thấp đến cao là $D, C, B, A$',
         'Đúng. Vì $%s < %s < 0 < %s$ nên thứ tự từ thấp đến cao là $D, C, B, A$.' % (sD, sC, sA)),
        ('Khoảng cách từ vị trí $D$ đến mặt biển bằng khoảng cách từ vị trí $A$ đến mặt biển',
         'Sai. $D$ cách mặt biển $%s\\text{ m}$ còn $A$ cách mặt biển $%s\\text{ m}$.' % (sD[1:], sA))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
