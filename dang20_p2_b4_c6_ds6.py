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

def bt_dang20_p2_b4_c6_ds6(self):
    # Dạng 20 (Ứng dụng): Bài toán diện tích mảnh vườn chia phần trồng cây ăn quả và trồng rau (TikZ)
    while True:
        len_g = random.choice([12, 15, 18, 20, 24])
        wid_g = Fraction(random.choice([15, 20, 25]), random.choice([2, 3, 4]))
        if wid_g.denominator > 1:
            S_total = len_g * wid_g
            f_tree = Fraction(random.choice([2, 3, 4]), random.choice([5, 7]))
            f_fruit = Fraction(random.choice([1, 2, 3]), random.choice([4, 5]))
            if f_tree.denominator > 1 and f_fruit.denominator > 1 and f_tree != f_fruit:
                S_tree = S_total * f_tree
                f_fruit_total = f_tree * f_fruit
                S_fruit = S_total * f_fruit_total
                f_rest = Fraction(1) - f_tree
                break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6,2.8);\n'
        '\\draw[line width=1pt] (3.6,0) -- (3.6,2.8);\n'
        '\\draw[line width=1pt, dashed] (0,1.4) -- (3.6,1.4);\n'
        '\\node at (1.8,2.1) {Cây ăn quả};\n'
        '\\node at (1.8,0.7) {Cây lấy gỗ};\n'
        '\\node at (4.8,1.4) {Trồng rau};\n'
        '\\node[below] at (3,0) {$%s\\text{ m}$};\n'
        '\\node[left] at (0,1.4) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (len_g, _fmt_frac(wid_g))

    noidungcauhoi = ('Một mảnh vườn hình chữ nhật có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$. Người ta dành $%s$ diện tích vườn để trồng cây (gồm cây ăn quả và cây lấy gỗ), phần còn lại để trồng rau; biết rằng trong khu trồng cây, diện tích trồng cây ăn quả chiếm $%s$. Xét tính đúng, sai của các khẳng định sau:\n%s' % (
        len_g, _fmt_frac(wid_g), _fmt_frac(f_tree), _fmt_frac(f_fruit), tikz
    ))

    l1 = [
        ('\\True Tổng diện tích của mảnh vườn là $%s\\text{ m}^2$' % _fmt_frac(S_total),
         'Đúng. Diện tích mảnh vườn là $%s \\cdot %s = %s\\text{ m}^2$.' % (len_g, _fmt_frac(wid_g), _fmt_frac(S_total))),
        ('Tổng diện tích của mảnh vườn là $%s\\text{ m}^2$' % _fmt_frac(2 * (len_g + wid_g)),
         'Sai. $%s\\text{ m}$ là chu vi chứ không phải diện tích; diện tích đúng là $%s\\text{ m}^2$.' % (_fmt_frac(2 * (len_g + wid_g)), _fmt_frac(S_total)))
    ]
    l2 = [
        ('\\True Diện tích khu trồng cây ăn quả chiếm $%s$ diện tích cả mảnh vườn' % _fmt_frac(f_fruit_total),
         'Đúng. Phân số chỉ diện tích trồng cây ăn quả so với cả vườn là $%s \\cdot %s = %s$.' % (_fmt_frac(f_tree), _fmt_frac(f_fruit), _fmt_frac(f_fruit_total))),
        ('Diện tích khu trồng cây ăn quả chiếm $%s$ diện tích cả mảnh vườn' % _fmt_frac(f_tree + f_fruit),
         'Sai. Phải lấy tích $%s \\cdot %s = %s$.' % (_fmt_frac(f_tree), _fmt_frac(f_fruit), _fmt_frac(f_fruit_total)))
    ]
    l3 = [
        ('\\True Diện tích phần đất trồng cây ăn quả bằng $%s\\text{ m}^2$' % _fmt_frac(S_fruit),
         'Đúng. Diện tích trồng cây ăn quả là $%s \\cdot %s = %s\\text{ m}^2$.' % (_fmt_frac(S_total), _fmt_frac(f_fruit_total), _fmt_frac(S_fruit))),
        ('Diện tích phần đất trồng cây là $%s\\text{ m}^2$' % _fmt_frac(S_total / f_tree),
         'Sai. Diện tích phần đất trồng cây là $%s \\cdot %s = %s\\text{ m}^2$.' % (_fmt_frac(S_total), _fmt_frac(f_tree), _fmt_frac(S_tree)))
    ]
    l4 = [
        ('\\True Phần đất trồng rau chiếm $%s$ diện tích cả mảnh vườn' % _fmt_frac(f_rest),
         'Đúng. Phần còn lại trồng rau chiếm $1 - %s = %s$ diện tích mảnh vườn.' % (_fmt_frac(f_tree), _fmt_frac(f_rest))),
        ('Diện tích trồng rau gấp đôi diện tích trồng cây ăn quả' if (f_rest != 2 * f_fruit_total) else 'Diện tích trồng rau nhỏ hơn diện tích trồng cây ăn quả',
         'Sai. Phần trồng rau chiếm $%s$ diện tích vườn, trong khi cây ăn quả chiếm $%s$.' % (_fmt_frac(f_rest), _fmt_frac(f_fruit_total)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
