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

def bt_dang1_p2_b1_c7_ds6(self):
    # Dạng 1: Phân loại dãy các số (phân số thập phân, số thập phân âm, phân số viết được thành phân số thập phân)
    n_p10 = random.choice([17, 23, 29, 31, 43])
    p10 = random.choice([10, 100])
    n_neg10 = -random.choice([13, 27, 39, 41, 57])
    k_red = random.choice([3, 7, 9])
    # A fraction whose denominator is 15 or 35, reducible to 5 -> decimal fraction -m/5 = -2m/10
    m_red = random.choice([1, 2, 3, 4])
    num_red = -m_red * k_red
    den_red = 5 * k_red
    dec_red = _fmt_dec_int_p10(-2 * m_red, 1)

    n_bad = random.choice([5, 7, 11, 13])
    d_bad = random.choice([3, 7, 9, 11])
    while math.gcd(n_bad, d_bad) != 1:
        n_bad += 1

    dec_neg = _fmt_dec_int_p10(-random.choice([105, 204, 312, 418]), 2)
    int_neg = -random.choice([8, 12, 15, 24])

    noidungcauhoi = ('Cho các số sau: $\\dfrac{%s}{%s}$; $\\dfrac{%s}{1\\,000}$; $\\dfrac{%s}{%s}$; $\\dfrac{-%s}{%s}$; $%s$; $%s$. Xét tính đúng, sai của các khẳng định sau:' % (
        n_p10, p10, n_neg10, num_red, den_red, n_bad, d_bad, dec_neg, int_neg
    ))

    l1 = [
        ('\\True Có đúng hai phân số trong dãy viết sẵn dưới dạng phân số thập phân là $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{1\\,000}$' % (n_p10, p10, n_neg10),
         'Đúng. Phân số thập phân có mẫu là lũy thừa của $10$, nên trong dãy chỉ có $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{1\\,000}$.' % (n_p10, p10, n_neg10)),
        ('Chỉ có một phân số thập phân trong dãy là $\\dfrac{%s}{%s}$ vì tử số của phân số thập phân phải dương' % (n_p10, p10),
         'Sai. Phân số có tử số âm và mẫu số là lũy thừa của $10$ như $\\dfrac{%s}{1\\,000}$ vẫn là phân số thập phân.' % n_neg10)
    ]
    l2 = [
        ('\\True Phân số $\\dfrac{%s}{%s}$ tuy chưa có mẫu là lũy thừa của $10$ nhưng viết được thành số thập phân là $%s$' % (num_red, den_red, dec_red),
         'Đúng. Rút gọn $\\dfrac{%s}{%s} = \\dfrac{-%s}{5} = \\dfrac{-%s}{10} = %s$.' % (num_red, den_red, m_red, 2 * m_red, dec_red)),
        ('Phân số $\\dfrac{%s}{%s}$ không thể viết được dưới dạng số thập phân hữu hạn' % (num_red, den_red),
         'Sai. Ta có $\\dfrac{%s}{%s} = \\dfrac{-%s}{5} = \\dfrac{-%s}{10} = %s$.' % (num_red, den_red, m_red, 2 * m_red, dec_red))
    ]
    l3 = [
        ('\\True Số $%s$ không phải là số thập phân âm mà là số nguyên âm' % int_neg,
         'Đúng. Số $%s$ là số nguyên âm, còn $%s$ mới là số thập phân âm.' % (int_neg, dec_neg)),
        ('Cả hai số $%s$ và $%s$ đều là số thập phân âm' % (dec_neg, int_neg),
         'Sai. Số $%s$ là số thập phân âm, còn $%s$ là số nguyên âm.' % (dec_neg, int_neg))
    ]
    l4 = [
        ('\\True Phân số $\\dfrac{-%s}{%s}$ viết ở dạng tối giản và không thể viết thành phân số thập phân' % (n_bad, d_bad),
         'Đúng. Mẫu số $%s$ có ước nguyên tố là $%s$ khác $2$ và $5$ nên $\\dfrac{-%s}{%s}$ không viết được thành phân số thập phân.' % (d_bad, d_bad, n_bad, d_bad)),
        ('Phân số $\\dfrac{-%s}{%s}$ bằng số thập phân $-%s,%s$' % (n_bad, d_bad, n_bad, d_bad),
         'Sai. $\\dfrac{-%s}{%s}$ không viết được thành phân số thập phân, và càng không bằng $-%s,%s$.' % (n_bad, d_bad, n_bad, d_bad))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
