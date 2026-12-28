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

def bt_dang20_p2_b5_c6_ds6(self):
    # Dạng 20 (Ứng dụng): Chiếc bánh nướng cắt thành các phần không bằng nhau (mở rộng Bài 6.41, TikZ)
    # 3 parts summing to 1: p1 = 1/n, p2 = 3/n, p3 = (n-4)/n -> e.g. n = 8: (1/8, 3/8, 4/8) or n = 10: (1/10, 3/10, 6/10) or n = 12: (2/12, 3/12, 7/12)
    configs = [
        (Fraction(1, 8), Fraction(3, 8), Fraction(4, 8), 8),
        (Fraction(1, 10), Fraction(3, 10), Fraction(6, 10), 10),
        (Fraction(1, 12), Fraction(5, 12), Fraction(6, 12), 12)
    ]
    p1, p2, p3, base_d = random.choice(configs)
    W = base_d * random.choice([40, 50, 60])
    eaten = p1 + p2
    w_eaten = int(W * eaten)
    w_rem = int(W * p3)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (4.8,4.8);\n'
        '\\draw[line width=1pt] (0,0) -- (4.8,4.8);\n'
        '\\draw[line width=1pt] (2.4,2.4) -- (2.4,4.8);\n'
        '\\node[align=center] at (1.2,3.2) {Phần 2\\\\($%s$)};\n'
        '\\node[align=center] at (3.2,4.15) {Phần 1\\\\($%s$)};\n'
        '\\node[align=center] at (3.1,1.5) {Phần 3\\\\($%s$)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (_fmt_frac(p2), _fmt_frac(p1), _fmt_frac(p3))

    noidungcauhoi = ('Một chiếc bánh nướng hình vuông nặng $%s\\text{ g}$ được cắt thành $3$ phần có tỉ lệ so với cả chiếc bánh lần lượt là $%s$, $%s$ và $%s$ (minh họa như hình vẽ). Bạn Minh ăn hai phần bánh là Phần 1 và Phần 2. Xét tính đúng, sai của các khẳng định sau:\n%s' % (
        W, _fmt_frac(p1), _fmt_frac(p2), _fmt_frac(p3), tikz
    ))

    l1 = [
        ('\\True Tổng hai phần bánh bạn Minh đã ăn chiếm $%s$ chiếc bánh' % _fmt_frac(eaten),
         'Đúng. Tổng số phần bánh Minh ăn là $%s + %s = %s$ (chiếc bánh).' % (_fmt_frac(p1), _fmt_frac(p2), _fmt_frac(eaten))),
        ('Tổng hai phần bánh bạn Minh đã ăn chiếm $%s$ chiếc bánh' % _fmt_frac(p2 + p3),
         'Sai. Phần 1 và Phần 2 cộng lại bằng $%s + %s = %s$.' % (_fmt_frac(p1), _fmt_frac(p2), _fmt_frac(eaten)))
    ]
    l2 = [
        ('\\True Khối lượng bánh bạn Minh đã ăn là $%s\\text{ g}$' % w_eaten,
         'Đúng. Khối lượng bánh Minh ăn là $%s \\cdot %s = %s\\text{ g}$.' % (W, _fmt_frac(eaten), w_eaten)),
        ('Khối lượng bánh bạn Minh đã ăn là $%s\\text{ g}$' % (int(W * p1) + 20),
         'Sai. Minh đã ăn $%s \\cdot %s = %s\\text{ g}$.' % (W, _fmt_frac(eaten), w_eaten))
    ]
    l3 = [
        ('\\True Phần bánh còn lại (Phần 3) nặng $%s\\text{ g}$' % w_rem,
         'Đúng. Phần 3 nặng $%s \\cdot %s = %s\\text{ g}$.' % (W, _fmt_frac(p3), w_rem)),
        ('Phần 1 nặng hơn Phần 2',
         'Sai. Phần 1 nặng $%s\\text{ g}$ còn Phần 2 nặng $%s\\text{ g}$.' % (int(W * p1), int(W * p2)))
    ]
    l4 = [
        ('\\True Trong ba phần bánh, Phần 3 có khối lượng lớn nhất và bằng $%s$ cả chiếc bánh' % _fmt_frac(p3),
         'Đúng. Vì $%s > %s > %s$.' % (_fmt_frac(p3), _fmt_frac(p2), _fmt_frac(p1))),
        ('Tổng ba phân số $%s + %s + %s$ nhỏ hơn $1$' % (_fmt_frac(p1), _fmt_frac(p2), _fmt_frac(p3)),
         'Sai. Ba phần hợp thành toàn bộ chiếc bánh nên tổng bằng $1$.')
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
