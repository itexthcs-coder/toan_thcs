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

def bt_dang16_p2_b4_c6_ds6(self):
    # Dạng 16 (Ứng dụng): Tính toán kích thước, chu vi, diện tích hình chữ nhật và tam giác (TikZ)
    while True:
        len_r = Fraction(random.choice([5, 7, 9]), random.choice([2, 3, 4]))
        wid_r = Fraction(random.choice([3, 4, 5]), random.choice([5, 7]))
        if len_r > wid_r and len_r.denominator > 1 and wid_r.denominator > 1:
            area_r = len_r * wid_r
            peri_r = 2 * (len_r + wid_r)
            area_tri = Fraction(1, 2) * len_r * wid_r
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (4.5,2.4);\n'
        '\\draw[line width=1pt, dashed] (0,0) -- (4.5,2.4);\n'
        '\\fill (0,0) circle (1pt) node[below left] {$A$};\n'
        '\\fill (4.5,0) circle (1pt) node[below right] {$B$};\n'
        '\\fill (4.5,2.4) circle (1pt) node[above right] {$C$};\n'
        '\\fill (0,2.4) circle (1pt) node[above left] {$D$};\n'
        '\\node[below] at (2.25,0) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % _fmt_frac(len_r)

    noidungcauhoi = ('Một hình chữ nhật $ABCD$ có chiều dài $AB = %s\\text{ cm}$ và diện tích bằng $%s\\text{ cm}^2$ (minh họa như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s' % (
        _fmt_frac(len_r), _fmt_frac(area_r), tikz
    ))

    l1 = [
        ('\\True Chiều rộng $BC$ của hình chữ nhật bằng $%s\\text{ cm}$' % _fmt_frac(wid_r),
         'Đúng. Chiều rộng $BC = %s : %s = %s\\text{ cm}$.' % (_fmt_frac(area_r), _fmt_frac(len_r), _fmt_frac(wid_r))),
        ('Chiều rộng $BC$ của hình chữ nhật bằng $%s\\text{ cm}$' % _fmt_frac(area_r * len_r),
         'Sai. Phải lấy diện tích chia cho chiều dài, được $%s\\text{ cm}$.' % _fmt_frac(wid_r))
    ]
    l2 = [
        ('\\True Chu vi của hình chữ nhật $ABCD$ bằng $%s\\text{ cm}$' % _fmt_frac(peri_r),
         'Đúng. Chu vi là $2 \\cdot \\left(%s + %s\\right) = %s\\text{ cm}$.' % (_fmt_frac(len_r), _fmt_frac(wid_r), _fmt_frac(peri_r))),
        ('Chu vi của hình chữ nhật $ABCD$ bằng $%s\\text{ cm}$' % _fmt_frac(len_r + wid_r),
         'Sai. Cần nhân tổng chiều dài và chiều rộng với $2$, nên chu vi bằng $%s\\text{ cm}$.' % _fmt_frac(peri_r))
    ]
    l3 = [
        ('\\True Tam giác $ABC$ (có cạnh đáy $AB$ và chiều cao $BC$) có diện tích bằng $%s\\text{ cm}^2$' % _fmt_frac(area_tri),
         'Đúng. Diện tích tam giác $ABC$ bằng $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.' % (_fmt_frac(len_r), _fmt_frac(wid_r), _fmt_frac(area_tri))),
        ('Diện tích tam giác $ABC$ bằng $\\dfrac{1}{3}$ diện tích hình chữ nhật $ABCD$',
         'Sai. Đường chéo $AC$ chia hình chữ nhật thành hai tam giác bằng nhau nên diện tích tam giác $ABC$ bằng $\\dfrac{1}{2}$ diện tích hình chữ nhật.')
    ]
    ratio_wh = wid_r / len_r
    l4 = [
        ('\\True Tỉ số giữa chiều rộng và chiều dài của hình chữ nhật là $%s$' % _fmt_frac(ratio_wh),
         'Đúng. $%s : %s = %s$.' % (_fmt_frac(wid_r), _fmt_frac(len_r), _fmt_frac(ratio_wh))),
        ('Nếu chiều dài giảm đi $2$ lần và giữ nguyên diện tích thì chiều rộng giảm đi $2$ lần',
         'Sai. Khi tích không đổi và một thừa số giảm $2$ lần thì thừa số kia phải tăng lên $2$ lần.')
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
