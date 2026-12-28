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

def bt_dang17_p2_b1_c7_ds6(self):
    # Dạng 17 (Thực tế): Nhiệt độ đông đặc của các chất (mở rộng Bài 7.4 trang 30 B28.pdf)
    # Rượu (-114,5 .. -117,2), Thủy ngân (-38,83), Axeton (-94,7), Nước (0) -> random small variations for X, Y, Z
    t_alc = -random.choice([1142, 1175, 1184]) # /10 -> -114,2 .. -118,4
    t_ace = -random.choice([946, 954, 962])    # /10 -> -94,6 .. -96,2
    t_hg  = -3883                              # /100 -> -38,83 (fixed physical fact for mercury!)
    t_chk = -50

    s_alc = _fmt_dec_int_p10(t_alc, 1)
    s_ace = _fmt_dec_int_p10(t_ace, 1)
    s_hg  = _fmt_dec_int_p10(t_hg, 2)

    noidungcauhoi = ('Nhiệt độ đông đặc là nhiệt độ mà tại đó chất chuyển từ thể lỏng sang thể rắn. Biết nhiệt độ đông đặc của bốn chất lỏng là: rượu ($%s^\\circ\\text{C}$), axeton ($%s^\\circ\\text{C}$), thủy ngân ($%s^\\circ\\text{C}$) và nước ($0^\\circ\\text{C}$). Xét tính đúng, sai của các khẳng định sau:' % (
        s_alc, s_ace, s_hg
    ))

    l1 = [
        ('\\True Chất có nhiệt độ đông đặc thấp nhất trong bốn chất là rượu, cao nhất là nước',
         'Đúng. Vì $%s < %s < %s < 0$ nên rượu thấp nhất và nước cao nhất.' % (s_alc, s_ace, s_hg)),
        ('Thủy ngân có nhiệt độ đông đặc thấp hơn axeton',
         'Sai. Vì $38,83 < %s$ nên $-38,83 > %s$, tức nhiệt độ đông đặc của thủy ngân cao hơn axeton.' % (s_ace[1:], s_ace))
    ]
    l2 = [
        ('\\True Sắp xếp nhiệt độ đông đặc của bốn chất theo thứ tự từ bé đến lớn là: $%s^\\circ\\text{C};\\;%s^\\circ\\text{C};\\;%s^\\circ\\text{C};\\;0^\\circ\\text{C}$' % (s_alc, s_ace, s_hg),
         'Đúng. So sánh các số âm cho $%s < %s < %s < 0$.' % (s_alc, s_ace, s_hg)),
        ('Sắp xếp nhiệt độ đông đặc từ bé đến lớn là: $0^\\circ\\text{C};\\;%s^\\circ\\text{C};\\;%s^\\circ\\text{C};\\;%s^\\circ\\text{C}$' % (s_hg, s_ace, s_alc),
         'Sai. Đó là thứ tự từ lớn đến bé.')
    ]
    l3 = [
        ('\\True Ở nhiệt độ $-50^\\circ\\text{C}$, thủy ngân đã chuyển sang thể rắn còn rượu và axeton vẫn ở thể lỏng',
         'Đúng. Vì $-50 < -38,83$ nên thủy ngân đã đông đặc, còn $-50 > %s$ và $-50 > %s$ nên rượu và axeton vẫn ở thể lỏng.' % (s_ace, s_alc)),
        ('Ở nhiệt độ $-50^\\circ\\text{C}$, cả thủy ngân và axeton đều ở thể rắn',
         'Sai. Nhiệt độ $-50^\\circ\\text{C}$ cao hơn nhiệt độ đông đặc của axeton ($%s^\\circ\\text{C}$) nên axeton vẫn ở thể lỏng.' % s_ace)
    ]
    l4 = [
        ('\\True Nhiệt độ đông đặc của thủy ngân viết dưới dạng phân số thập phân là $\\left(\\dfrac{-3\\,883}{100}\\right)^\\circ\\text{C}$',
         'Đúng. $-38,83 = \\dfrac{-3\\,883}{100}$.'),
        ('Số đối của nhiệt độ đông đặc của thủy ngân là $-38,83$',
         'Sai. Số đối của $-38,83$ là $38,83$.')
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
