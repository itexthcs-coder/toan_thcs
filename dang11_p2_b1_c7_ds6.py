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

def bt_dang11_p2_b1_c7_ds6(self):
    # Dạng 11: Phân tích vị trí bốn điểm A, B, C, D biểu diễn số thập phân trên trục số (TikZ cố định tọa độ)
    # Fixed TikZ number line from -2 to 2 (x = 0 to 10, 2.5cm per unit? Let's use 4 ticks per unit = 0.25 step, or 2 ticks per unit = 0.5?
    # Let's use 16 intervals of 0.5cm each -> x from 0 to 8, representing [-2, 2] with 4 sub-intervals per unit!
    # Wait: scale value! Step in {25, 50} hundredths per subtick!
    # If subtick = 0,25 (4 subticks per 1 unit): major labels at i=0 (-2), 4 (-1), 8 (0), 12 (1), 16 (2)
    # If subtick = 0,50 (4 subticks per 2 units): major labels at i=0 (-4), 4 (-2), 8 (0), 12 (2), 16 (4)
    # Fixed coordinates on axis: A at i=2 (x=1.0), B at i=5 (x=2.5), C at i=11 (x=5.5), D at i=14 (x=7.0).
    # Notice i=2 (-1.5 units from 0 -> idx -6) and i=14 (+1.5 units from 0 -> idx +6) are OPPOSITES!
    step_mode = random.choice([25, 50])
    # Major tick step in units = 1 if step_mode==25 else 2
    u = 1 if step_mode == 25 else 2
    lbls = (-2 * u, -1 * u, 0, 1 * u, 2 * u)
    # Values in hundredths: A is at tick -6 from origin(8), B at -3, C at +3, D at +6!
    # Wait: B at -3 and C at +3 would make TWO opposite pairs! Let's break symmetry for B/C:
    # A at i=1 (-7 ticks from 8), B at i=5 (-3 ticks from 8), C at i=10 (+2 ticks from 8), D at i=15 (+7 ticks from 8)!
    # Check: A and D are opposites (-7 vs +7)! B (-3) and C (+2) are NOT opposites!
    vA = -7 * step_mode
    vB = -3 * step_mode
    vC = 2 * step_mode
    vD = 7 * step_mode

    sA = _fmt_dec_int_p10(vA, 2)
    sB = _fmt_dec_int_p10(vB, 2)
    sC = _fmt_dec_int_p10(vC, 2)
    sD = _fmt_dec_int_p10(vD, 2)
    s_step = _fmt_dec_int_p10(step_mode, 2)

    subticks = '\n'.join(
        '\\draw[line width=1pt] (%s,-0.07) -- (%s,0.07);' % (round(i * 0.5, 2), round(i * 0.5, 2))
        for i in range(17)
    )
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-0.4,0) -- (8.8,0);\n'
        '%s\n'
        '\\draw[line width=1pt] (0,-0.16) -- (0,0.16) node[below=10pt] {$%s$};\n'
        '\\draw[line width=1pt] (2,-0.16) -- (2,0.16) node[below=10pt] {$%s$};\n'
        '\\draw[line width=1pt] (4,-0.16) -- (4,0.16) node[below=10pt] {$%s$};\n'
        '\\draw[line width=1pt] (6,-0.16) -- (6,0.16) node[below=10pt] {$%s$};\n'
        '\\draw[line width=1pt] (8,-0.16) -- (8,0.16) node[below=10pt] {$%s$};\n'
        '\\fill (0.5,0) circle (1.5pt) node[above=5pt] {$A$};\n'
        '\\fill (2.5,0) circle (1.5pt) node[above=5pt] {$B$};\n'
        '\\fill (5,0) circle (1.5pt) node[above=5pt] {$C$};\n'
        '\\fill (7.5,0) circle (1.5pt) node[above=5pt] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (subticks, lbls[0], lbls[1], lbls[2], lbls[3], lbls[4])

    noidungcauhoi = ('Quan sát trục số dưới đây (các khoảng chia nhỏ bằng nhau) với bốn điểm $A, B, C, D$. Xét tính đúng, sai của các khẳng định sau:\n%s' % tikz)

    l1 = [
        ('\\True Mỗi khoảng chia nhỏ trên trục số ứng với $%s$ đơn vị' % s_step,
         'Đúng. Từ $0$ đến $%s$ được chia thành $4$ khoảng bằng nhau, nên mỗi khoảng ứng với $%s$ đơn vị.' % (lbls[3], s_step)),
        ('Mỗi khoảng chia nhỏ trên trục số ứng với $%s$ đơn vị' % _fmt_dec_int_p10(step_mode // 5 * 2, 2),
         'Sai. Từ $0$ đến $%s$ có $4$ khoảng chia nhỏ bằng nhau, mỗi khoảng ứng với $%s$ đơn vị.' % (lbls[3], s_step))
    ]
    l2 = [
        ('\\True Điểm $A$ biểu diễn số $%s$ và điểm $B$ biểu diễn số $%s$' % (sA, sB),
         'Đúng. Điểm $A$ cách gốc $0$ về bên trái $7$ khoảng nhỏ nên biểu diễn $%s$; điểm $B$ cách gốc $0$ về bên trái $3$ khoảng nhỏ nên biểu diễn $%s$.' % (sA, sB)),
        ('Điểm $B$ biểu diễn số $%s$' % _fmt_dec_int_p10(vB - step_mode, 2),
         'Sai. Điểm $B$ nằm bên trái gốc $0$ đúng $3$ khoảng chia nhỏ, ứng với $%s$.' % sB)
    ]
    l3 = [
        ('\\True Hai điểm $A$ và $D$ biểu diễn hai số thập phân đối nhau',
         'Đúng. Điểm $A$ biểu diễn $%s$ và điểm $D$ biểu diễn $%s$, đây là hai số đối nhau.' % (sA, sD)),
        ('Hai điểm $B$ và $C$ biểu diễn hai số đối nhau',
         'Sai. Điểm $B$ biểu diễn $%s$ (cách $0$ là $3$ khoảng) còn điểm $C$ biểu diễn $%s$ (cách $0$ là $2$ khoảng).' % (sB, sC))
    ]
    l4 = [
        ('\\True Điểm $C$ biểu diễn số $%s$ và theo thứ tự tăng dần ta có $%s < %s < %s < %s$' % (sC, sA, sB, sC, sD),
         'Đúng. Trên trục số nằm ngang chiều từ trái sang phải, thứ tự điểm là $A, B, C, D$ tương ứng $%s < %s < %s < %s$.' % (sA, sB, sC, sD)),
        ('Giá trị biểu diễn tại điểm $A$ lớn hơn tại điểm $B$',
         'Sai. Điểm $A$ nằm bên trái điểm $B$ trên trục số nên $%s < %s$.' % (sA, sB))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
