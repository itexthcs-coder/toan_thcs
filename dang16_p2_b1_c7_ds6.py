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

def bt_dang16_p2_b1_c7_ds6(self):
    # Dạng 16 (Thực tế): Nhiệt độ tại bốn địa điểm / khung giờ (mở rộng Hình 7.1b Pha Đin & Vận dụng B28)
    t_pd_s = -random.choice([34, 42, 48, 56])   # -3,4 .. -5,6
    t_pd_t = -random.choice([18, 24, 29])       # -1,8 .. -2,9 (warmer than morning)
    t_sp   = -random.choice([125, 165, 215])    # /100 -> -1,25 .. -2,15
    t_hn   = random.choice([45, 52, 64])        # +4,5 .. +6,4

    s_pds = _fmt_dec_int_p10(t_pd_s, 1)
    s_pdt = _fmt_dec_int_p10(t_pd_t, 1)
    s_sp  = _fmt_dec_int_p10(t_sp, 2)
    s_hn  = _fmt_dec_int_p10(t_hn, 1)

    noidungcauhoi = ('Trong một đợt rét đậm, nhiệt độ ghi nhận tại bốn trạm đo như sau: Pha Đin lúc 6 giờ là $%s^\\circ\\text{C}$, Pha Đin lúc 19 giờ hôm trước là $%s^\\circ\\text{C}$, Sa Pa lúc 6 giờ là $%s^\\circ\\text{C}$ và Hà Nội lúc 6 giờ là $%s^\\circ\\text{C}$. Xét tính đúng, sai của các khẳng định sau:' % (
        s_pds, s_pdt, s_sp, s_hn
    ))

    l1 = [
        ('\\True Có $3$ số đo nhiệt độ dưới $0^\\circ\\text{C}$ được biểu diễn bằng số thập phân âm',
         'Đúng. Ba số đo âm là $%s$; $%s$ và $%s$ (đều dưới $0^\\circ\\text{C}$).' % (s_pds, s_pdt, s_sp)),
        ('Chỉ có $2$ số đo nhiệt độ dưới $0^\\circ\\text{C}$',
         'Sai. Cả ba số $%s$; $%s$; $%s$ đều mang dấu “$-$” nên đều dưới $0^\\circ\\text{C}$.' % (s_pds, s_pdt, s_sp))
    ]
    l2 = [
        ('\\True Tại Pha Đin, thời điểm 6 giờ sáng có nhiệt độ thấp hơn thời điểm 19 giờ hôm trước',
         'Đúng. Vì $%s > %s$ nên $%s < %s$, tức lúc 6 giờ rét hơn.' % (s_pds[1:], s_pdt[1:], s_pds, s_pdt)),
        ('Tại Pha Đin, nhiệt độ lúc 6 giờ sáng cao hơn lúc 19 giờ hôm trước',
         'Sai. Ta có $%s < %s$ nên nhiệt độ lúc 6 giờ thấp hơn.' % (s_pds, s_pdt))
    ]
    l3 = [
        ('\\True Trong bốn số đo trên, nhiệt độ thấp nhất là $%s^\\circ\\text{C}$ (tại Pha Đin lúc 6 giờ)' % s_pds,
         'Đúng. Vì $%s < %s < %s < %s$.' % (s_pds, s_pdt, s_sp, s_hn)),
        ('Nhiệt độ tại Sa Pa thấp hơn nhiệt độ tại Pha Đin lúc 6 giờ',
         'Sai. Vì $%s < %s$ nên $%s > %s$, tức Sa Pa ấm hơn Pha Đin lúc 6 giờ.' % (s_sp[1:], s_pds[1:], s_sp, s_pds))
    ]
    l4 = [
        ('\\True Sắp xếp các số đo nhiệt độ từ lạnh nhất đến ấm nhất là: $%s;\\;%s;\\;%s;\\;%s$' % (s_pds, s_pdt, s_sp, s_hn),
         'Đúng. Kiểm tra các số âm và số dương cho $%s < %s < %s < %s$.' % (s_pds, s_pdt, s_sp, s_hn)),
        ('Nhiệt độ tại Sa Pa viết dưới dạng phân số thập phân là $\\left(\\dfrac{%s}{10}\\right)^\\circ\\text{C}$' % t_sp,
         'Sai. Số $%s$ có $2$ chữ số ở phần thập phân nên phải viết là $\\dfrac{%s}{100}$.' % (s_sp, t_sp))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
