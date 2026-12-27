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

def bt_dang9_p2_b2_c6_ds6(self):
    # Dạng 9: Chuyển đổi phân số dương > 1 sang hỗn số và hỗn số dương sang phân số
    q1 = random.choice([3, 4, 5, 6, 7])
    b1 = random.choice([4, 5, 7, 8, 9])
    r1 = random.choice([1, 2, 3])
    while r1 >= b1 or math.gcd(r1, b1) != 1:
        r1 = 1
    a1 = q1 * b1 + r1

    q2 = random.choice([2, 3, 4, 5])
    b2 = random.choice([7, 9, 11, 13])
    r2 = random.choice([2, 3, 4])
    while r2 >= b2 or math.gcd(r2, b2) != 1:
        r2 = 2
    a2 = q2 * b2 + r2

    noidungcauhoi = ('Cho phân số $P = \\dfrac{%s}{%s}$ và hỗn số dương $Q = %s\\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a1, b1, q2, r2, b2))

    l1 = [
        ('\\True Khi chia $%s$ cho $%s$, ta được thương là $%s$ và số dư là $%s$' % (a1, b1, q1, r1),
         'Đúng. Vì $%s = %s \\cdot %s + %s$ (với $0 < %s < %s$) nên thương là $%s$ và số dư là $%s$.' % (a1, q1, b1, r1, r1, b1, q1, r1)),
        ('Khi chia $%s$ cho $%s$, số dư của phép chia là $%s$' % (a1, b1, r1 + 1 if r1 + 1 < b1 else b1 - 1),
         'Sai. Phép chia $%s : %s$ cho thương $%s$ và dư $%s$.' % (a1, b1, q1, r1))
    ]
    l2 = [
        ('\\True Phân số $P$ viết dưới dạng hỗn số dương là $%s\\dfrac{%s}{%s}$' % (q1, r1, b1),
         'Đúng. Do $%s = %s \\cdot %s + %s$ nên $P = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$.' % (a1, q1, b1, r1, a1, b1, q1, r1, b1)),
        ('Phân số $P$ viết dưới dạng hỗn số dương là $%s\\dfrac{%s}{%s}$' % (r1, q1, b1) if r1 < b1 and q1 < b1 else 'Phân số $P$ viết dưới dạng hỗn số dương là $%s\\dfrac{%s}{%s}$' % (q1 + 1, r1, b1),
         'Sai. Phần nguyên là thương $%s$ và tử số của phần phân số là số dư $%s$, nên $P = %s\\dfrac{%s}{%s}$.' % (q1, r1, q1, r1, b1))
    ]
    l3 = [
        ('\\True Hỗn số $Q$ viết dưới dạng phân số là $\\dfrac{%s}{%s}$' % (a2, b2),
         'Đúng. Ta có $Q = %s\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$.' % (q2, r2, b2, q2, b2, r2, b2, a2, b2)),
        ('Hỗn số $Q$ viết dưới dạng phân số là $\\dfrac{%s}{%s}$' % (q2 * r2 + b2, b2),
         'Sai. Phải lấy phần nguyên nhân mẫu số rồi cộng tử số: $\\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$.' % (q2, b2, r2, b2, a2, b2))
    ]
    l4 = [
        ('\\True Hỗn số $Q$ nằm giữa hai số tự nhiên liên tiếp là $%s$ và $%s$' % (q2, q2 + 1),
         'Đúng. Vì $0 < \\dfrac{%s}{%s} < 1$ nên $%s < %s + \\dfrac{%s}{%s} < %s + 1 = %s$.' % (r2, b2, q2, q2, r2, b2, q2, q2 + 1)),
        ('Giá trị của hỗn số $Q$ lớn hơn $%s$' % (q2 + 1),
         'Sai. Vì phần phân số $\\dfrac{%s}{%s} < 1$ nên $Q = %s + \\dfrac{%s}{%s} < %s$.' % (r2, b2, q2, r2, b2, q2 + 1))
    ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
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
    return content
