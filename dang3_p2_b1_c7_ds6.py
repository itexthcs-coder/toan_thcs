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

def bt_dang3_p2_b1_c7_ds6(self):
    # Dạng 3: Phân tích cấu tạo phần số nguyên và phần thập phân của số thập phân âm -abc,def
    digs = random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 6)
    a, b, c, d, e, f = digs
    s = '-%s%s%s,%s%s%s' % (a, b, c, d, e, f)
    sum_dec = d + e + f
    sum_int = a + b + c

    noidungcauhoi = ('Cho số thập phân âm $x = %s$. Xét tính đúng, sai của các khẳng định sau:' % s)

    l1 = [
        ('\\True Phần số nguyên của $x$ là $-%s%s%s$ và phần thập phân gồm các chữ số ở các hàng phần mười, phần trăm, phần nghìn lần lượt là $%s$; $%s$; $%s$' % (a, b, c, d, e, f),
         'Đúng. Theo cấu tạo số thập phân, bên trái dấu phẩy là phần số nguyên $-%s%s%s$, bên phải dấu phẩy lần lượt là hàng phần mười ($%s$), phần trăm ($%s$) và phần nghìn ($%s$).' % (a, b, c, d, e, f)),
        ('Phần số nguyên của $x$ là $-%s%s%s$ và chữ số hàng phần mười là $%s$' % (a, b, c, e),
         'Sai. Chữ số đầu tiên bên phải dấu phẩy là $%s$ thuộc hàng phần mười.' % d)
    ]
    l2 = [
        ('\\True Chữ số $%s$ thuộc hàng chục của phần số nguyên' % b,
         'Đúng. Trong phần số nguyên $-%s%s%s$, chữ số $%s$ nằm ở hàng chục.' % (a, b, c, b)),
        ('Chữ số $%s$ thuộc hàng đơn vị của phần số nguyên' % b,
         'Sai. Hàng đơn vị của phần số nguyên là chữ số $%s$, còn chữ số $%s$ ở hàng chục.' % (c, b))
    ]
    l3 = [
        ('\\True Tổng ba chữ số ở phần thập phân của $x$ bằng $%s$' % sum_dec,
         'Đúng. Tổng ba chữ số ở phần thập phân là $%s + %s + %s = %s$.' % (d, e, f, sum_dec)),
        ('Tổng ba chữ số ở phần thập phân của $x$ bằng $%s$' % sum_int,
         'Sai. $%s$ là tổng ba chữ số của phần số nguyên; tổng ba chữ số ở phần thập phân là $%s + %s + %s = %s$.' % (sum_int, d, e, f, sum_dec))
    ]
    l4 = [
        ('\\True Số $x$ có thể viết thành phân số thập phân là $\\dfrac{-%s%s%s%s%s%s}{1\\,000}$' % (a, b, c, d, e, f),
         'Đúng. Vì phần thập phân của $%s$ có $3$ chữ số nên $%s = \\dfrac{-%s%s%s%s%s%s}{1\\,000}$.' % (s, s, a, b, c, d, e, f)),
        ('Số $x$ viết dưới dạng phân số thập phân có mẫu là $100$',
         'Sai. Phần thập phân có $3$ chữ số nên mẫu số thập phân phải là $1\\,000$.')
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
