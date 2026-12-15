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


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n

def fmt_set(vals):
    return '\\{' + '; '.join(str(v) for v in vals) + '\\}'

def classify_bools(bools):
    if all(bools):
        return 'Biến cố chắc chắn'
    if not any(bools):
        return 'Biến cố không thể'
    return 'Biến cố ngẫu nhiên'

def pick_distinct_wrongs(true_str, cand_list):
    seen = {true_str}
    wrongs = []
    for c in cand_list:
        if c not in seen:
            seen.add(c)
            wrongs.append(c)
        if len(wrongs) == 3:
            break
    return wrongs

def bt_dang15_p1_b1_c8_ds7(self):
    # Dạng 15: Tìm giá trị nguyên nhỏ nhất hoặc lớn nhất của tham số m để biến cố chắc chắn hoặc không thể
    S = sorted(random.sample(range(3, 25), 5))
    mn, mx = S[0], S[-1]
    mode = random.choice(['lt_certain', 'gt_certain', 'lt_imp', 'gt_imp'])
    if mode == 'lt_certain':
        ans = mx + 1
        stmt = '$x < m$'
        target = 'chắc chắn'
        ask = 'nhỏ nhất'
        reason = 'mọi phần tử của $S$ đều nhỏ hơn $m$, tức là $m > %s$. Vì $m \\in \\mathbb{Z}$ nên giá trị nhỏ nhất là $m = %s$' % (mx, ans)
        cands = [mx, mx - 1, ans + 1, mn]
    elif mode == 'gt_certain':
        ans = mn - 1
        stmt = '$x > m$'
        target = 'chắc chắn'
        ask = 'lớn nhất'
        reason = 'mọi phần tử của $S$ đều lớn hơn $m$, tức là $m < %s$. Vì $m \\in \\mathbb{Z}$ nên giá trị lớn nhất là $m = %s$' % (mn, ans)
        cands = [mn, mn + 1, ans - 1, mx]
    elif mode == 'lt_imp':
        ans = mn
        stmt = '$x < m$'
        target = 'không thể'
        ask = 'lớn nhất'
        reason = 'không có phần tử nào của $S$ nhỏ hơn $m$, tức là $m \\le %s$. Vì $m \\in \\mathbb{Z}$ nên giá trị lớn nhất là $m = %s$' % (mn, ans)
        cands = [mn - 1, mn + 1, mx, mn + 2]
    else:
        ans = mx
        stmt = '$x > m$'
        target = 'không thể'
        ask = 'nhỏ nhất'
        reason = 'không có phần tử nào của $S$ lớn hơn $m$, tức là $m \\ge %s$. Vì $m \\in \\mathbb{Z}$ nên giá trị nhỏ nhất là $m = %s$' % (mx, ans)
        cands = [mx + 1, mx - 1, mn, mx + 2]

    da = '$m = %s$' % ans
    wrongs = pick_distinct_wrongs(da, ['$m = %s$' % c for c in cands])
    noidungcauhoi = ('Chọn ngẫu nhiên một số $x$ từ tập hợp $S = %s$. Tìm số nguyên $m$ \\textbf{%s} để biến cố "%s" là \\textbf{biến cố %s}.'
                     % (fmt_set(S), ask, stmt, target))
    list_1 = ['\\True ' + da] + wrongs
    random.shuffle(list_1)
    loigiai = ('Để biến cố "%s" là biến cố %s trên $S = %s$ thì %s.' % (stmt, target, fmt_set(S), reason))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
