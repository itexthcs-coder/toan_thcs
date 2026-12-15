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

def bt_dang3_p1_b1_c8_ds7(self):
    # Dạng 3: Phân loại biến cố về số chấm khi gieo một con xúc xắc cân đối
    faces = [1, 2, 3, 4, 5, 6]
    kind = random.choice(['certain', 'impossible', 'random'])
    if kind == 'certain':
        sub = random.choice([1, 2])
        if sub == 1:
            k = random.choice([7, 8, 9])
            stmt = 'Số chấm xuất hiện trên con xúc xắc nhỏ hơn $%s$' % k
            bools = [f < k for f in faces]
            reason = 'mặt xuất hiện chỉ có thể nhận một trong các số chấm $1; 2; 3; 4; 5; 6$, tất cả đều nhỏ hơn $%s$' % k
        else:
            k = random.choice([0, -1])
            stmt = 'Số chấm xuất hiện trên con xúc xắc lớn hơn $%s$' % k
            bools = [f > k for f in faces]
            reason = 'mọi mặt của xúc xắc đều có số chấm từ $1$ đến $6$ nên đều lớn hơn $%s$' % k
    elif kind == 'impossible':
        sub = random.choice([1, 2])
        if sub == 1:
            k = random.choice([7, 8, 9, 10])
            stmt = 'Số chấm xuất hiện trên con xúc xắc bằng $%s$' % k
            bools = [f == k for f in faces]
            reason = 'con xúc xắc chỉ có $6$ mặt từ $1$ đến $6$ chấm nên không bao giờ xuất hiện mặt $%s$ chấm' % k
        else:
            k = random.choice([6, 7])
            stmt = 'Số chấm xuất hiện trên con xúc xắc lớn hơn $%s$' % k
            bools = [f > k for f in faces]
            reason = 'số chấm lớn nhất có thể xuất hiện là $6$ nên không thể lớn hơn $%s$' % k
    else:
        sub = random.choice([1, 2, 3])
        if sub == 1:
            k = random.choice([1, 2, 3, 4, 5, 6])
            other = 1 if k != 1 else 2
            stmt = 'Số chấm xuất hiện trên con xúc xắc bằng $%s$' % k
            bools = [f == k for f in faces]
            reason = 'nếu ra mặt $%s$ chấm thì biến cố xảy ra, nếu ra mặt $%s$ chấm thì biến cố không xảy ra' % (k, other)
        elif sub == 2:
            k = random.choice([2, 3, 4])
            stmt = 'Số chấm xuất hiện trên con xúc xắc lớn hơn $%s$' % k
            bools = [f > k for f in faces]
            reason = 'nếu ra mặt $6$ chấm thì biến cố xảy ra, nhưng nếu ra mặt $1$ chấm thì biến cố không xảy ra'
        else:
            stmt = 'Số chấm xuất hiện trên con xúc xắc là số nguyên tố'
            bools = [is_prime(f) for f in faces]
            reason = 'nếu ra mặt $2$ chấm thì biến cố xảy ra, nhưng nếu ra mặt $4$ chấm thì biến cố không xảy ra'

    da = classify_bools(bools)
    wrongs = pick_distinct_wrongs(da, ['Biến cố chắc chắn', 'Biến cố không thể', 'Biến cố ngẫu nhiên', 'Biến cố không xác định'])
    noidungcauhoi = ('Gieo ngẫu nhiên một con xúc xắc cân đối có $6$ mặt (từ $1$ đến $6$ chấm). Biến cố "%s" là loại biến cố nào?' % stmt)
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
