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


def bt_dang20_p2_b3_c6_ds6(self):
    # Dạng 20: Bài toán thực tế tính kích thước và chu vi hàng rào mảnh vườn hình chữ nhật (TikZ)
    while True:
        b1, b2 = random.sample([3, 4, 5, 6, 8], 2)
        if math.lcm(b1, b2) > 24:
            continue
        L_int = random.randint(8, 12)
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, 2 * b2) if math.gcd(i, b2) == 1])
        f_len = Fraction(L_int * b1 + r1, b1)
        f_diff = Fraction(a2, b2)
        f_wid = f_len - f_diff
        f_half_p = f_len + f_wid
        f_perim = 2 * f_half_p
        b_gate = random.choice([2, 4])
        f_gate = Fraction(3, b_gate) if b_gate == 2 else Fraction(5, 4)
        f_fence = f_perim - f_gate
        if f_wid > 3 and f_wid.denominator > 1 and f_half_p.denominator > 1 and f_perim.denominator > 1 and f_fence.denominator > 1:
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1.1pt] (0,0)--(5.0,0)--(5.0,2.8)--(0,2.8)--(0,0);\n'
        '\\draw[line width=2.2pt, white] (2.0,0)--(3.0,0);\n'
        '\\draw[line width=1pt, dashed] (2.0,0)--(3.0,0);\n'
        '\\node[above] at (2.5,2.85) {Chiều dài: $\\dfrac{%s}{%s}\\text{ m}$};\n'
        '\\node[right] at (5.08,1.4) {Chiều rộng};\n'
        '\\node[below] at (2.5,-0.08) {Cổng: $\\dfrac{%s}{%s}\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (f_len.numerator, f_len.denominator, f_gate.numerator, f_gate.denominator)
    )

    noidungcauhoi = ('Một mảnh vườn hình chữ nhật có chiều dài $\\dfrac{%s}{%s}\\text{ m}$, chiều rộng kém chiều dài $\\dfrac{%s}{%s}\\text{ m}$. Người ta làm hàng rào xung quanh mảnh vườn và chừa lại một lối cổng rộng $\\dfrac{%s}{%s}\\text{ m}$ (như hình vẽ).\n%s\nXét tính đúng, sai của các khẳng định sau:' % (f_len.numerator, f_len.denominator, f_diff.numerator, f_diff.denominator, f_gate.numerator, f_gate.denominator, tikz))

    l1 = [
        ('\\True Chiều rộng của mảnh vườn là $\\dfrac{%s}{%s}\\text{ m}$' % (f_wid.numerator, f_wid.denominator),
         'Đúng. Chiều rộng bằng $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (m)}$.' % (f_len.numerator, f_len.denominator, f_diff.numerator, f_diff.denominator, f_wid.numerator, f_wid.denominator)),
        ('Chiều rộng của mảnh vườn là $\\dfrac{%s}{%s}\\text{ m}$' % ((f_len + f_diff).numerator, (f_len + f_diff).denominator),
         'Sai. Chiều rộng kém chiều dài nên phải làm phép trừ, được $\\dfrac{%s}{%s}\\text{ m}$.' % (f_wid.numerator, f_wid.denominator))
    ]
    l2 = [
        ('\\True Nửa chu vi của mảnh vườn hình chữ nhật là $\\dfrac{%s}{%s}\\text{ m}$' % (f_half_p.numerator, f_half_p.denominator),
         'Đúng. Nửa chu vi bằng $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (m)}$.' % (f_len.numerator, f_len.denominator, f_wid.numerator, f_wid.denominator, f_half_p.numerator, f_half_p.denominator)),
        ('Nửa chu vi của mảnh vườn là $\\dfrac{%s}{%s}\\text{ m}$' % (f_perim.numerator, f_perim.denominator),
         'Sai. $\\dfrac{%s}{%s}\\text{ m}$ là cả chu vi, còn nửa chu vi là $\\dfrac{%s}{%s}\\text{ m}$.' % (f_perim.numerator, f_perim.denominator, f_half_p.numerator, f_half_p.denominator))
    ]
    l3 = [
        ('\\True Tổng chiều dài hàng rào cần làm (đã trừ phần cổng) là $\\dfrac{%s}{%s}\\text{ m}$' % (f_fence.numerator, f_fence.denominator),
         'Đúng. Chiều dài hàng rào là $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (m)}$.' % (f_perim.numerator, f_perim.denominator, f_gate.numerator, f_gate.denominator, f_fence.numerator, f_fence.denominator)),
        ('Tổng chiều dài hàng rào cần làm là $\\dfrac{%s}{%s}\\text{ m}$' % ((f_perim + f_gate).numerator, (f_perim + f_gate).denominator),
         'Sai. Phải lấy chu vi trừ đi phần cổng $\\dfrac{%s}{%s}\\text{ m}$, không phải cộng thêm.' % (f_gate.numerator, f_gate.denominator))
    ]
    qf, rf = f_fence.numerator // f_fence.denominator, f_fence.numerator % f_fence.denominator
    l4 = [
        ('\\True Nếu đổi độ dài hàng rào sang hỗn số dương ta được $%s\\dfrac{%s}{%s}\\text{ m}$' % (qf, rf, f_fence.denominator),
         'Đúng. Vì $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}\\text{ (m)}$.' % (f_fence.numerator, f_fence.denominator, qf, rf, f_fence.denominator)),
        ('Chiều dài mảnh vườn viết thành hỗn số là $%s\\dfrac{%s}{%s}\\text{ m}$' % (L_int + 1, r1, b1),
         'Sai. Chiều dài mảnh vườn bằng $%s\\dfrac{%s}{%s}\\text{ m}$.' % (L_int, r1, b1))
    ]

    while True:
        ds = [random.choice(l1), random.choice(l2), random.choice(l3), random.choice(l4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True ')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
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
    return content
