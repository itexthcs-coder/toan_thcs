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

def bt_dang7_p2_b5_c6_ds6(self):
    # Dạng 7: Phân tích bài toán tính giá trị biểu thức B = f1*b + f2*b - b : f3 tại b (6.40)
    while True:
        f1 = Fraction(1, random.choice([2, 3, 4]))
        f2 = Fraction(random.choice([1, 2]), random.choice([5, 6, 9]))
        f3_inv = Fraction(random.choice([2, 3, 4]), random.choice([5, 7, 9]))
        f3 = Fraction(1) / f3_inv
        inner = f1 + f2 - f3_inv
        b_val = Fraction(random.choice([3, 5, 7, 9]), random.choice([4, 8, 10]))
        if f1 != f2 and f3.denominator > 1 and b_val.denominator > 1 and inner != 0:
            B_val = b_val * inner
            if B_val.denominator > 1:
                break

    b_tex = _fmt_frac(b_val)
    noidungcauhoi = ('Cho biểu thức $B = %s \\cdot b + %s \\cdot b - b : %s$ với $b = %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_frac(f1), _fmt_frac(f2), _fmt_frac(f3), b_tex
    ))

    l1 = [
        ('\\True Đổi phép chia ở số hạng cuối thành phép nhân, ta viết được $b : %s = b \\cdot %s$' % (_fmt_frac(f3), _fmt_frac(f3_inv)),
         'Đúng. Muốn chia cho $%s$, ta nhân với phân số nghịch đảo $%s$.' % (_fmt_frac(f3), _fmt_frac(f3_inv))),
        ('Số hạng cuối $b : %s$ viết thành $b \\cdot %s$' % (_fmt_frac(f3), _fmt_frac(f3)),
         'Sai. Phải nhân với phân số nghịch đảo là $%s$.' % _fmt_frac(f3_inv))
    ]
    l2 = [
        ('\\True Sau khi đặt $b$ làm thừa số chung, ta có $B = b \\cdot %s$' % _fmt_frac(inner),
         'Đúng. $B = b \\cdot \\left(%s + %s - %s\\right) = b \\cdot %s$.' % (_fmt_frac(f1), _fmt_frac(f2), _fmt_frac(f3_inv), _fmt_frac(inner))),
        ('Sau khi đặt $b$ làm thừa số chung, biểu thức trong ngoặc có giá trị là $%s$' % _fmt_frac(f1 + f2 + f3_inv),
         'Sai. Trước số hạng thứ ba là dấu trừ nên kết quả trong ngoặc là $%s$.' % _fmt_frac(inner))
    ]
    l3 = [
        ('\\True Giá trị của biểu thức $B$ tại $b = %s$ bằng $%s$' % (b_tex, _fmt_frac(B_val)),
         'Đúng. $B = %s \\cdot %s = %s$.' % (b_tex, _fmt_frac(inner), _fmt_frac(B_val))),
        ('Giá trị của biểu thức $B$ tại $b = %s$ bằng $%s$' % (b_tex, _fmt_frac(-B_val)),
         'Sai. Tính đúng được $B = %s$.' % _fmt_frac(B_val))
    ]
    l4 = [
        ('\\True Phân số nghịch đảo của $B$ là $%s$' % _fmt_frac(Fraction(1) / B_val),
         'Đúng. Vì $B = %s$ nên phân số nghịch đảo của $B$ là $%s$.' % (_fmt_frac(B_val), _fmt_frac(Fraction(1) / B_val))),
        ('Tại $b = %s$, giá trị của $B$ là một số nguyên' % b_tex,
         'Sai. $B = %s$ có mẫu số bằng $%s > 1$ nên không phải số nguyên.' % (_fmt_frac(B_val), B_val.denominator))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
