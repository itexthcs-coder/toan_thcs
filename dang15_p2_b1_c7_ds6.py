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

def bt_dang15_p2_b1_c7_ds6(self):
    # Dạng 15: Lập luận so sánh ba số thập phân âm bằng cách bổ sung chữ số 0 vào phần thập phân
    ip = random.choice([6, 9, 11, 15])
    d1 = random.choice([2, 3, 4])
    d3 = random.choice([5, 7, 8])
    d2_hi = random.choice([6, 7, 8])
    # A = -ip,d1 ; B = -ip,d1 0 d3 ; C = -ip,d1 d2_hi
    # Positive parts: ip,d100 < ip,d10 d3 < ip,d1 d2_hi 0
    # So negative: C < B < A!
    sA = '-%s,%s' % (ip, d1)
    sA_pad = '-%s,%s00' % (ip, d1)
    sB = '-%s,%s0%s' % (ip, d1, d3)
    sC = '-%s,%s%s' % (ip, d1, d2_hi)
    sC_pad = '-%s,%s%s0' % (ip, d1, d2_hi)

    noidungcauhoi = ('Cho ba số thập phân âm $A = %s$; $B = %s$ và $C = %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        sA, sB, sC
    ))

    l1 = [
        ('\\True Khi viết thêm chữ số $0$ vào tận cùng bên phải phần thập phân, ta được $A = %s$ và $C = %s$' % (sA_pad, sC_pad),
         'Đúng. Viết thêm chữ số $0$ vào bên phải phần thập phân không làm thay đổi giá trị số thập phân.'),
        ('Số $A = %s$ lớn hơn $%s$ vì phần thập phân của $A$ có ít chữ số hơn' % (sA, sA_pad),
         'Sai. Hai số $%s$ và $%s$ bằng nhau.' % (sA, sA_pad))
    ]
    l2 = [
        ('\\True Trong ba số đã cho, số lớn nhất là $A = %s$' % sA,
         'Đúng. Vì $%s < %s < %s$ nên $%s > %s > %s$, số lớn nhất là $A = %s$.' % (sA_pad[1:], sB[1:], sC_pad[1:], sA, sB, sC, sA)),
        ('Trong ba số đã cho, số lớn nhất là $C = %s$' % sC,
         'Sai. $C = %s$ có số đối lớn nhất nên $C$ là số nhỏ nhất.' % sC)
    ]
    l3 = [
        ('\\True Thứ tự từ bé đến lớn của ba số là $C < B < A$',
         'Đúng. Do $%s > %s > %s$ nên $%s < %s < %s$.' % (sC_pad[1:], sB[1:], sA_pad[1:], sC, sB, sA)),
        ('Vì phần thập phân của $B$ đứng giữa $A$ và $C$ theo số chữ số nên $A < C < B$',
         'Sai. So sánh đúng các hàng phần mười, phần trăm, phần nghìn cho $C < B < A$.')
    ]
    l4 = [
        ('\\True Số $B = %s$ nhỏ hơn $-%s,%s$ nhưng lớn hơn $-%s,%s1$' % (sB, ip, d1, ip, d1),
         'Đúng. Vì $%s,%s00 < %s,%s0%s < %s,%s10$ nên $-%s,%s > %s > -%s,%s1$.' % (ip, d1, ip, d1, d3, ip, d1, ip, d1, sB, ip, d1)),
        ('Số $B = %s$ bằng số $-%s,%s%s$' % (sB, ip, d1, d3),
         'Sai. Chữ số $0$ ở hàng phần trăm không thể bỏ đi, nên $%s > -%s,%s%s$.' % (sB, ip, d1, d3))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
