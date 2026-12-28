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

def bt_dang19_p2_b1_c7_ds6(self):
    # Dạng 19 (Thực tế): Kết quả độ chênh lệch so với mức chuẩn trong thi đấu nhảy xa (dùng phân số thập phân & số thập phân)
    # Four athletes: An (pos: +0,18), Bình (-0,15), Chi (-1/4 = -0,25), Dũng (-12/100 = -0,12)
    a_val = random.choice([14, 18, 22])         # /100 -> +0,14 .. +0,22
    b_val = -random.choice([15, 19, 21])        # /100 -> -0,15 .. -0,21
    c_num = -random.choice([1, 3])              # /4 -> -0,25 or -0,75! Keep -1/4 = -0.25 or -3/10
    c_choice = random.choice([(-1, 4, -25), (-3, 20, -15), (-7, 25, -28)])
    if c_choice[2] == b_val:
        c_choice = (-7, 25, -28)
    c_num, c_den, c_val = c_choice
    d_val = -random.choice([6, 8, 9])           # /100 -> -0,06 .. -0,09

    sa = _fmt_dec_int_p10(a_val, 2)
    sb = _fmt_dec_int_p10(b_val, 2)
    sc = _fmt_dec_int_p10(c_val, 2)
    sd = _fmt_dec_int_p10(d_val, 2)

    pairs_rank = [('An', a_val, sa), ('Bình', b_val, sb), ('Chi', c_val, sc), ('Dũng', d_val, sd)]
    ranked_desc = sorted(pairs_rank, key=lambda t: t[1], reverse=True)
    worst = ranked_desc[-1]
    second_best = ranked_desc[1]

    noidungcauhoi = ('Trong vòng loại môn nhảy xa, huấn luyện viên ghi lại độ chênh lệch thành tích của bốn vận động viên so với mức chuẩn quy định (dương là vượt chuẩn, âm là chưa đạt chuẩn): An đạt $+%s\\text{ m}$; Bình đạt $%s\\text{ m}$; Chi đạt $\\dfrac{%s}{%s}\\text{ m}$ và Dũng đạt $\\dfrac{%s}{100}\\text{ m}$. Xét tính đúng, sai của các khẳng định sau:' % (
        sa, sb, c_num, c_den, d_val
    ))

    l1 = [
        ('\\True Chỉ có một vận động viên vượt mức chuẩn là An',
         'Đúng. Trong bốn người, chỉ có An có độ chênh lệch dương ($+%s\\text{ m} > 0$), còn Bình, Chi, Dũng đều âm.' % sa),
        ('Có hai vận động viên vượt mức chuẩn là An và Dũng',
         'Sai. Dũng có độ chênh lệch là $\\dfrac{%s}{100} = %s < 0$ nên chưa đạt chuẩn.' % (d_val, sd))
    ]
    l2 = [
        ('\\True Viết theo đơn vị mét dưới dạng số thập phân, kết quả của Chi và Dũng lần lượt là $%s$ và $%s$' % (sc, sd),
         'Đúng. Ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{100} = %s$ và $\\dfrac{%s}{100} = %s$.' % (c_num, c_den, c_val, sc, d_val, sd)),
        ('Thành tích của Dũng viết dưới dạng số thập phân là $%s$' % _fmt_dec_int_p10(d_val * 10, 2),
         'Sai. Vì mẫu là $100$ nên $\\dfrac{%s}{100} = %s$.' % (d_val, sd))
    ]
    l3 = [
        ('\\True Trong ba người chưa đạt chuẩn, người đạt thành tích tốt nhất (gần mức chuẩn nhất) là Dũng',
         'Đúng. Vì $%s > %s$ và $%s > %s$ nên Dũng ($%s\\text{ m}$) tốt nhất trong nhóm chưa đạt chuẩn.' % (sd, sb, sd, sc, sd)),
        ('Trong ba người chưa đạt chuẩn, người đạt thành tích tốt nhất là Bình',
         'Sai. $%s$ nhỏ hơn $%s$, nên Bình đạt thấp hơn Dũng.' % (sb, sd))
    ]
    l4 = [
        ('\\True Người có thành tích thấp nhất trong cả bốn vận động viên là %s' % worst[0],
         'Đúng. Sắp xếp từ cao đến thấp: %s.' % (';\\;'.join('%s (%s)' % (n, s) for n, _, s in ranked_desc))),
        ('Người đứng thứ nhì trong cả bốn vận động viên là %s' % ranked_desc[2][0],
         'Sai. Người đứng thứ nhì là %s với kết quả $%s\\text{ m}$.' % (second_best[0], second_best[2]))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
