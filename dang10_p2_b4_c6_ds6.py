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

def bt_dang10_p2_b4_c6_ds6(self):
    # Dạng 10: Tìm x trong phương trình chứa dấu ngoặc (a/b * x + c/d) : e/f = g/h
    while True:
        fa = Fraction(random.choice([2, 3, 4, 5]), random.choice([3, 5, 7]))
        fc = Fraction(random.choice([1, 2, 3]), random.choice([2, 4, 5]))
        fe = Fraction(random.choice([2, 3, 5]), random.choice([3, 4, 7]))
        fg = Fraction(random.choice([-3, -2, 2, 3, 4]), random.choice([3, 5]))
        if fa.denominator > 1 and fe.denominator > 1 and abs(fg) != 1:
            bracket = fg * fe
            ax_val = bracket - fc
            x_val = ax_val / fa
            if x_val != 0 and x_val.denominator > 1:
                break

    ta, tc, te, tg = _fmt_frac(fa), _fmt_frac(fc), _fmt_frac(fe), _fmt_frac(fg)
    noidungcauhoi = ('Cho đẳng thức $\\left(%s x + %s\\right) : %s = %s$. Xét tính đúng, sai của các khẳng định sau:' % (ta, tc, te, tg))

    l1 = [
        ('\\True Sau bước đầu tiên, ta được biểu thức trong ngoặc $%s x + %s = %s$' % (ta, tc, _fmt_frac(bracket)),
         'Đúng. Muốn tìm số bị chia $\\left(%s x + %s\\right)$, ta lấy thương nhân với số chia: $%s \\cdot %s = %s$.' % (ta, tc, tg, te, _fmt_frac(bracket))),
        ('Sau bước đầu tiên, ta được $%s x + %s = %s$' % (ta, tc, _fmt_frac(fg / fe)),
         'Sai. Phải nhân $%s$ với $%s$, tức là $%s \\cdot %s = %s$.' % (tg, te, tg, te, _fmt_frac(bracket)))
    ]
    l2 = [
        ('\\True Tiếp theo, ta tính được $%s x = %s$' % (ta, _fmt_frac(ax_val)),
         'Đúng. $%s x = %s - %s = %s$.' % (ta, _fmt_frac(bracket), tc, _fmt_frac(ax_val))),
        ('Tiếp theo, ta tính được $%s x = %s$' % (ta, _fmt_frac(bracket + fc)),
         'Sai. Chuyển hạng tử $+ %s$ sang vế phải thì phải trừ đi $%s$, được $%s$.' % (tc, tc, _fmt_frac(ax_val)))
    ]
    l3 = [
        ('\\True Giá trị của $x$ tìm được là $%s$' % _fmt_frac(x_val),
         'Đúng. $x = %s : %s = %s \\cdot %s = %s$.' % (_fmt_frac(ax_val), ta, _fmt_frac(ax_val), _fmt_frac(Fraction(1) / fa), _fmt_frac(x_val))),
        ('Giá trị của $x$ tìm được là $%s$' % _fmt_frac(ax_val * fa),
         'Sai. Phải lấy $%s$ chia cho $%s$, được $x = %s$.' % (_fmt_frac(ax_val), ta, _fmt_frac(x_val)))
    ]
    is_neg = x_val < 0
    l4 = [
        ('\\True Giá trị $x$ tìm được là một phân số %s' % ('âm' if is_neg else 'dương'),
         'Đúng. $x = %s %s 0$.' % (_fmt_frac(x_val), '<' if is_neg else '>')),
        ('Giá trị $x$ tìm được là một phân số %s' % ('dương' if is_neg else 'âm'),
         'Sai. Vì $x = %s %s 0$.' % (_fmt_frac(x_val), '<' if is_neg else '>'))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
