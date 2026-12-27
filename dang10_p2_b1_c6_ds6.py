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

def bt_dang10_p2_b1_c6_ds6(self):
    # Dạng 10: Tìm số nguyên n để phân số có giá trị là một số nguyên (ước của tử số)
    # p in prime numbers {3, 5, 7} -> uoc cua p la {-p, -1, 1, p} (4 gia tri)
    # hoac p = 6 -> {-6, -3, -2, -1, 1, 2, 3, 6} (8 gia tri)
    p = random.choice([3, 5, 7])
    a = random.choice([1, 2, 3])
    # Phan so: p / (n - a)
    vals_m = [-p, -1, 1, p]  # n - a in vals_m -> n = m + a
    n_list = sorted([m + a for m in vals_m])
    n_str = ', '.join(str(v) for v in n_list)

    noidungcauhoi = ('Cho biểu thức $A = \\dfrac{%s}{n - %s}$ với $n$ là số nguyên và $n \\neq %s$. Xét tính đúng, sai của các khẳng định sau:' % (p, a, a))

    l1 = [
        ('\\True Với mọi số nguyên $n \\neq %s$, $A$ là một phân số có tử số bằng $%s$ và mẫu số bằng $n - %s$' % (a, p, a),
         'Đúng. Do $n \\in \\mathbb{Z}$ và $n \\neq %s$ nên $n - %s$ là một số nguyên khác $0$, do đó $A$ luôn là một phân số.' % (a, a)),
        ('Giá trị $n = %s$ cũng làm cho $A$ là một phân số' % (a),
         'Sai. Khi $n = %s$, mẫu số $n - %s = 0$ nên không cho ta một phân số.' % (a, a))
    ]
    l2 = [
        ('\\True Để $A$ là một số nguyên thì $n - %s$ phải là ước của $%s$' % (a, p),
         'Đúng. Phân số $\\dfrac{%s}{n - %s}$ nhận giá trị nguyên khi và chỉ khi $%s$ chia hết cho $n - %s$, tức là $n - %s$ là ước nguyên của $%s$.' % (p, a, p, a, a, p)),
        ('Chỉ cần $n - %s$ là ước tự nhiên của $%s$ nên không thể có trường hợp $n - %s < 0$' % (a, p, a),
         'Sai. Số nguyên âm cũng có thể là ước của $%s$ (ví dụ $-1$ và $-%s$), nên vẫn có giá trị $n - %s < 0$.' % (p, p, a))
    ]
    l3 = [
        ('\\True Có tất cả $4$ số nguyên $n$ để $A$ nhận giá trị là số nguyên, đó là: $%s$' % (n_str),
         'Đúng. Các ước nguyên của $%s$ là $\\{-%s; -1; 1; %s\\}$. Cho $n - %s$ lần lượt bằng các ước đó, ta tìm được $4$ giá trị là $n \\in \\{%s\\}$.' % (p, p, p, a, n_str)),
        ('Chỉ có đúng $2$ số nguyên $n$ để $A$ nhận giá trị là số nguyên',
         'Sai. Số $%s$ có $4$ ước nguyên là $-%s, -1, 1, %s$, nên có tới $4$ giá trị của $n$ là $%s$.' % (p, p, p, n_str))
    ]
    n_max = n_list[-1]
    n_min = n_list[0]
    l4 = [
        ('\\True Giá trị nguyên lớn nhất của $n$ để $A$ là số nguyên là $n = %s$, khi đó $A = 1$' % (n_max),
         'Đúng. Khi $n - %s = %s$ thì $n = %s$ (lớn nhất), khi đó $A = \\dfrac{%s}{%s} = 1$.' % (a, p, n_max, p, p)),
        ('Khi $n = %s$, biểu thức $A$ nhận giá trị bằng $%s$' % (n_min, p),
         'Sai. Với $n = %s$, mẫu số $n - %s = -%s$, nên $A = \\dfrac{%s}{-%s} = -1$ (không phải $%s$).' % (n_min, a, p, p, p, p))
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
