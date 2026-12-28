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

def bt_dang20_p1_b1_c7_ds6(self):
    # Dạng 20: Xác định số thập phân biểu diễn điểm trên trục số (TikZ)
    # Number line from -2 to 1 with tick spacing 0.2 (15 intervals of 0.2 from -2.0 to 1.0)
    # Length 9 cm -> 3 cm per 1 unit -> 0.6 cm per 0.2 unit
    idx_m = random.choice([-9, -8, -7, -6, -4, -3, -2, -1, 1, 2, 3, 4])
    # Position in tenth*2 = idx_m * 2 tenths (e.g. -8 -> -1.6; -3 -> -0.6; 2 -> 0.4)
    val10 = idx_m * 2
    ans_str = _fmt_dec_int_p10(val10, 1)
    x_coord = round(6.0 + idx_m * 0.6, 2)  # 0 is at x = 6.0; -2 is at x = 0.0; +1 is at x = 9.0

    subticks = '\n'.join(
        '\\draw[line width=1pt] (%s,-0.07) -- (%s,0.07);' % (round(i * 0.6, 2), round(i * 0.6, 2))
        for i in range(16)
    )
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-0.5,0) -- (9.8,0);\n'
        '%s\n'
        '\\draw[line width=1pt] (0,-0.16) -- (0,0.16) node[below=10pt] {$-2$};\n'
        '\\draw[line width=1pt] (3,-0.16) -- (3,0.16) node[below=10pt] {$-1$};\n'
        '\\draw[line width=1pt] (6,-0.16) -- (6,0.16) node[below=10pt] {$0$};\n'
        '\\draw[line width=1pt] (9,-0.16) -- (9,0.16) node[below=10pt] {$1$};\n'
        '\\fill (%s,0) circle (2pt) node[above=5pt] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (subticks, x_coord)

    da = '$%s$' % ans_str
    cands = [
        _fmt_dec_int_p10(-val10, 1),
        _fmt_dec_int_p10(val10 - 2, 1),
        _fmt_dec_int_p10(val10 + 2, 1),
        _fmt_dec_int_p10(val10 - 4, 1)
    ]
    chosen = []
    seen = {ans_str}
    for c in cands:
        if c not in seen:
            seen.add(c)
            chosen.append('$%s$' % c)
        if len(chosen) == 3:
            break

    list_1 = ['\\True ' + da] + chosen
    random.shuffle(list_1)

    noidungcauhoi = ('Trên trục số dưới đây, mỗi đơn vị được chia thành $5$ phần bằng nhau (mỗi vạch chia nhỏ ứng với $0,2$ đơn vị). Điểm $M$ biểu diễn số thập phân nào?\n%s' % tikz)
    loigiai = ('Mỗi khoảng chia nhỏ trên trục số ứng với $0,2$ đơn vị. Điểm $M$ nằm ở vị trí cách gốc $0$ về phía %s đúng $%s$ khoảng chia nhỏ, nên điểm $M$ biểu diễn số $%s$.' % (
        'bên trái (phần âm)' if val10 < 0 else 'bên phải (phần dương)',
        abs(idx_m), ans_str
    ))

    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
