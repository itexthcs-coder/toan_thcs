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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _fmt_op(s):
    if s.startswith('-'):
        return '(%s)' % s
    return s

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

def bt_dang9_p2_b2_c7_ds6(self):
    # Dạng 9: Phân tích hai phương trình tìm x dạng hai bước: a*x + b = c và (x - m) : n = p
    a = Fraction(random.choice([4, 5, 8, 12]), 10)
    x1 = -Fraction(random.choice([15, 25, 35, 45]), 10)
    b = Fraction(random.choice([12, 18, 24]), 10)
    c = a * x1 + b

    n = -Fraction(random.choice([5, 6, 8]), 10)
    p = Fraction(random.choice([15, 25, 35]), 10)
    m = Fraction(random.choice([12, 16, 24]), 10)
    x2 = p * n + m
    while x1 == x2:
        p = p + Fraction(1, 1)
        x2 = p * n + m

    sa, sb, sc, sx1 = _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(x1)
    sm, sn, sp, sx2 = _fmt_dec(m), _fmt_dec(n), _fmt_dec(p), _fmt_dec(x2)

    noidungcauhoi = ('Xét hai phép tìm $x$ sau: (1) $%s \\cdot x + %s = %s$ và (2) $(x - %s) : (%s) = %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        sa, sb, sc, sm, sn, sp
    ))
    l1 = [
        ('\\True Từ phương trình (1), ta tìm được $%s \\cdot x = %s$' % (sa, _fmt_dec(c - b)),
         'Đúng. $%s \\cdot x = %s - %s = %s$.' % (sa, sc, sb, _fmt_dec(c - b))),
        ('Từ phương trình (1), ta tìm được $%s \\cdot x = %s$' % (sa, _fmt_dec(c + b)),
         'Sai. Phải chuyển $+%s$ thành $-%s$, nên $%s \\cdot x = %s$.' % (sb, sb, sa, _fmt_dec(c - b)))
    ]
    l2 = [
        ('\\True Giá trị $x$ thỏa mãn phương trình (1) là $x = %s$' % sx1,
         'Đúng. $x = (%s) : %s = %s$.' % (_fmt_dec(c - b), sa, sx1)),
        ('Giá trị $x$ thỏa mãn phương trình (1) là $x = %s$' % _fmt_dec(-x1),
         'Sai. $(%s) : %s = %s < 0$.' % (_fmt_dec(c - b), sa, sx1))
    ]
    l3 = [
        ('\\True Từ phương trình (2), ta tìm được $x - %s = %s$ và $x = %s$' % (sm, _fmt_dec(p * n), sx2),
         'Đúng. $x - %s = %s \\cdot (%s) = %s \\Rightarrow x = %s + %s = %s$.' % (sm, sp, sn, _fmt_dec(p * n), _fmt_dec(p * n), sm, sx2)),
        ('Giá trị $x$ thỏa mãn phương trình (2) là $x = %s$' % _fmt_dec(p * n - m),
         'Sai. Từ $x - %s = %s$ suy ra $x = %s + %s = %s$.' % (sm, _fmt_dec(p * n), _fmt_dec(p * n), sm, sx2))
    ]
    l4 = [
        ('\\True Nghiệm của phương trình (1) %s nghiệm của phương trình (2)' % ('lớn hơn' if x1 > x2 else 'nhỏ hơn'),
         'Đúng. Vì $%s %s %s$.' % (sx1, '>' if x1 > x2 else '<', sx2)),
        ('Tổng hai giá trị $x$ tìm được từ (1) và (2) là một số dương',
         'Sai. Tổng hai số âm $%s + (%s) = %s < 0$.' % (sx1, sx2, _fmt_dec(x1 + x2)))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
