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

def bt_dang20_p1_b1_c8_ds7(self):
    # Dạng 20: Phân loại biến cố về tính chẵn/lẻ hoặc dấu của tổng/tích khi chọn x từ A và y từ B
    mode = random.choice(['sum_odd_certain', 'sum_even_imp', 'prod_even_certain', 'prod_sign_rand', 'prod_pos_certain'])
    if mode == 'sum_odd_certain':
        A = sorted(random.sample([2, 4, 6, 8], 3))
        B = sorted(random.sample([1, 3, 5, 7], 3))
        stmt = '$x + y$ là số lẻ'
        bools = [(a + b) % 2 == 1 for a in A for b in B]
        reason = 'mọi số $x \\in A$ đều chẵn và mọi số $y \\in B$ đều lẻ nên tổng $x + y$ luôn là số lẻ'
    elif mode == 'sum_even_imp':
        A = sorted(random.sample([2, 4, 6, 8], 3))
        B = sorted(random.sample([1, 3, 5, 7], 3))
        stmt = '$x + y$ là số chẵn'
        bools = [(a + b) % 2 == 0 for a in A for b in B]
        reason = 'tổng của một số chẵn ($x \\in A$) và một số lẻ ($y \\in B$) luôn là số lẻ, không bao giờ chẵn'
    elif mode == 'prod_even_certain':
        A = sorted(random.sample([2, 4, 6], 3))
        B = sorted(random.sample([1, 3, 5, 7], 3))
        stmt = '$x \\cdot y$ là số chẵn'
        bools = [(a * b) % 2 == 0 for a in A for b in B]
        reason = 'mọi số $x \\in A$ đều là số chẵn nên tích $x \\cdot y$ luôn chia hết cho $2$'
    elif mode == 'prod_sign_rand':
        A = [-3, -1, 2, 4]
        B = [-5, -2]
        stmt = '$x \\cdot y > 0$'
        bools = [(a * b) > 0 for a in A for b in B]
        reason = 'chẳng hạn với $x = -3; y = -5$ thì $x \\cdot y = 15 > 0$ (xảy ra), còn với $x = 2; y = -5$ thì $x \\cdot y = -10 < 0$ (không xảy ra)'
    else:
        A = [-5, -3, -1]
        B = [-4, -2]
        stmt = '$x \\cdot y > 0$'
        bools = [(a * b) > 0 for a in A for b in B]
        reason = 'vì mọi $x \\in A$ và mọi $y \\in B$ đều là số âm nên tích hai số âm luôn dương ($x \\cdot y > 0$)'

    da = classify_bools(bools)
    wrongs = pick_distinct_wrongs(da, ['Biến cố chắc chắn', 'Biến cố không thể', 'Biến cố ngẫu nhiên', 'Biến cố vô nghiệm'])
    noidungcauhoi = ('Cho hai tập hợp $A = %s$ và $B = %s$. Chọn ngẫu nhiên một số $x \\in A$ và một số $y \\in B$. Biến cố "%s" là loại biến cố nào?'
                     % (fmt_set(A), fmt_set(B), stmt))
    list_1 = ['\\True ' + da] + wrongs
    random.shuffle(list_1)
    loigiai = ('Xét các cặp $(x; y)$ với $x \\in A$ và $y \\in B$, ta thấy %s.\\\\\nVậy biến cố đã cho là \\textbf{%s}.' % (reason, da.lower()))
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
