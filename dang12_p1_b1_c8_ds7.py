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

def bt_dang12_p1_b1_c8_ds7(self):
    # Dạng 12: Phân loại biến cố về tích hoặc hiệu số chấm khi gieo hai con xúc xắc
    faces = [1, 2, 3, 4, 5, 6]
    pairs = [(a, b) for a in faces for b in faces]
    case = random.choice(['prod_prime_big', 'prod_pos', 'diff_lt6', 'prod_even'])
    if case == 'prod_prime_big':
        p = random.choice([7, 11, 13])
        stmt = 'Tích số chấm xuất hiện trên hai con xúc xắc bằng $%s$' % p
        bools = [a * b == p for a, b in pairs]
        reason = 'tích của hai số tự nhiên từ $1$ đến $6$ không thể bằng số nguyên tố $%s$ (vì $%s > 6$ chỉ phân tích được thành $1 \\cdot %s$)' % (p, p, p)
    elif case == 'prod_pos':
        stmt = 'Tích số chấm xuất hiện trên hai con xúc xắc lớn hơn hoặc bằng $1$'
        bools = [a * b >= 1 for a, b in pairs]
        reason = 'mỗi con xúc xắc đều có ít nhất $1$ chấm nên tích số chấm nhỏ nhất là $1 \\cdot 1 = 1 \\ge 1$'
    elif case == 'diff_lt6':
        stmt = 'Hiệu giữa số chấm lớn hơn và số chấm nhỏ hơn (hoặc bằng nhau) trên hai con xúc xắc nhỏ hơn $6$'
        bools = [abs(a - b) < 6 for a, b in pairs]
        reason = 'chênh lệch lớn nhất giữa hai mặt xúc xắc là $6 - 1 = 5 < 6$'
    else:
        stmt = 'Tích số chấm xuất hiện trên hai con xúc xắc là số chẵn'
        bools = [(a * b) % 2 == 0 for a, b in pairs]
        reason = 'nếu ra $(2; 3)$ thì tích là $6$ (chẵn, biến cố xảy ra), còn nếu ra $(1; 3)$ thì tích là $3$ (lẻ, biến cố không xảy ra)'

    da = classify_bools(bools)
    wrongs = pick_distinct_wrongs(da, ['Biến cố chắc chắn', 'Biến cố không thể', 'Biến cố ngẫu nhiên', 'Biến cố không xác định'])
    noidungcauhoi = ('Gieo đồng thời hai con xúc xắc cân đối ($6$ mặt từ $1$ đến $6$ chấm). Biến cố "%s" là loại biến cố nào?' % stmt)
    list_1 = ['\\True ' + da] + wrongs
    random.shuffle(list_1)
    loigiai = ('Vì %s nên biến cố đã cho là \\textbf{%s}.' % (reason, da.lower()))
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
