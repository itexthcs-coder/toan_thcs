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

def bt_dang15_p2_b2_c6_ds6(self):
    # Dạng 15: Tìm số tự nhiên n để phân số a/n viết thành hỗn số dương có phần nguyên bằng k
    k = random.choice([2, 3, 4])
    n1 = random.choice([5, 6, 7])
    r = random.choice([1, 2, 3])
    while r >= n1:
        r = 2
    a = k * n1 + r
    # Khi n la uoc? Khong: k <= a/n < k+1 va n khong la uoc cua a.
    # n_low = floor(a / (k+1)) + 1, n_high = floor(a / k) (tru n neu a % n == 0)
    n_min = a // (k + 1) + 1
    n_max = a // k
    valid_ns = [n for n in range(n_min, n_max + 1) if a % n != 0]
    while len(valid_ns) < 2:
        n1 += 1
        a = k * n1 + r
        n_min = a // (k + 1) + 1
        n_max = a // k
        valid_ns = [n for n in range(n_min, n_max + 1) if a % n != 0]

    # Pick one valid n in valid_ns
    n_pick = valid_ns[0]
    rem_pick = a % n_pick

    noidungcauhoi = ('Cho phân số $\\dfrac{%s}{n}$ với $n$ là số tự nhiên khác $0$. Xét tính đúng, sai của các khẳng định sau:' % (a))

    l1 = [
        ('\\True Khi $n = %s$, phân số $\\dfrac{%s}{%s}$ viết được dưới dạng hỗn số dương là $%s\\dfrac{%s}{%s}$' % (n_pick, a, n_pick, k, rem_pick, n_pick),
         'Đúng. Phép chia $%s : %s$ được thương là $%s$ và dư $%s$, nên $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$.' % (a, n_pick, k, rem_pick, a, n_pick, k, rem_pick, n_pick)),
        ('Khi $n = %s$, phân số $\\dfrac{%s}{%s}$ nhỏ hơn $%s$' % (n_pick, a, n_pick, k),
         'Sai. Vì $%s = %s \\cdot %s + %s > %s \\cdot %s$ nên $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s} > %s$.' % (a, k, n_pick, rem_pick, k, n_pick, a, n_pick, k, rem_pick, n_pick, k))
    ]
    n_small = a // (k + 1)
    l2 = [
        ('\\True Với $n = %s$, giá trị của $\\dfrac{%s}{n}$ lớn hơn hoặc bằng $%s$ nên phần nguyên (nếu viết thành hỗn số hoặc số tự nhiên) không còn bằng $%s$' % (n_small, a, k + 1, k),
         'Đúng. Với $n = %s$, ta có $%s \\ge %s \\cdot %s = %s$ nên $\\dfrac{%s}{%s} \\ge %s > %s$.' % (n_small, a, k + 1, n_small, (k + 1) * n_small, a, n_small, k + 1, k)),
        ('Với $n = %s$, phân số $\\dfrac{%s}{n}$ viết được dưới dạng hỗn số dương có phần nguyên là $%s$' % (a, a, k),
         'Sai. Khi $n = %s$ thì $\\dfrac{%s}{%s} = 1$, không phải hỗn số có phần nguyên $%s$.' % (a, a, a, k))
    ]
    valid_str = ', '.join(str(v) for v in valid_ns)
    l3 = [
        ('\\True Tất cả các số tự nhiên $n$ để $\\dfrac{%s}{n}$ viết được dưới dạng hỗn số dương có phần nguyên bằng $%s$ là $n \\in \\{%s\\}$' % (a, k, valid_str),
         'Đúng. Để $\\dfrac{%s}{n}$ viết thành hỗn số dương có phần nguyên $%s$ thì $%s \\cdot n < %s < %s \\cdot n$, suy ra $%s \\le n \\le %s$ (loại giá trị làm $%s$ chia hết cho $n$ nếu có). Kiểm tra ta được $n \\in \\{%s\\}$.' % (a, k, k, a, k + 1, n_min, n_max, a, valid_str)),
        ('Chỉ có duy nhất $1$ số tự nhiên $n$ để $\\dfrac{%s}{n}$ viết được dưới dạng hỗn số dương có phần nguyên bằng $%s$' % (a, k),
         'Sai. Có tới $%s$ số tự nhiên thỏa mãn là $n \\in \\{%s\\}$.' % (len(valid_ns), valid_str))
    ]
    l4 = [
        ('\\True Với mọi số tự nhiên $n > %s$, phân số $\\dfrac{%s}{n}$ luôn nhỏ hơn $1$ và không viết được thành hỗn số dương' % (a, a),
         'Đúng. Khi $n > %s$ thì $0 < \\dfrac{%s}{n} < 1$, nên không thể viết thành hỗn số dương.' % (a, a)),
        ('Mọi số tự nhiên $n < %s$ đều làm cho phân số $\\dfrac{%s}{n}$ viết được dưới dạng hỗn số dương' % (a, a),
         'Sai. Nếu $n$ là ước của $%s$ (ví dụ $n = 1$) thì $\\dfrac{%s}{n}$ là số tự nhiên (chia hết), không viết thành hỗn số dương.' % (a, a))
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
