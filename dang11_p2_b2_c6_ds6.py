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

def bt_dang11_p2_b2_c6_ds6(self):
    # Dạng 11: So sánh hỗn số dương với phân số lớn hơn 1 và hỗn số khác bằng hai cách
    q1 = random.choice([2, 3, 4])
    b1 = random.choice([3, 4, 5])
    r1 = random.choice([1, 2, 3])
    while r1 >= b1 or math.gcd(r1, b1) != 1:
        r1 = 1
    t1 = q1 * b1 + r1
    f1 = Fraction(t1, b1)

    b2 = random.choice([4, 6, 8, 9])
    while b2 == b1:
        b2 = 6
    # Chon t2 sao cho f2 != f1 nhung co cung phan nguyen q1
    r2 = random.choice([1, b2 - 1])
    while math.gcd(r2, b2) != 1 or Fraction(q1 * b2 + r2, b2) == f1:
        r2 += 1
        if r2 >= b2:
            b2 = 7
            r2 = 2
            break
    t2 = q1 * b2 + r2
    f2 = Fraction(t2, b2)

    # Hon so thu ba co phan nguyen q1 + 1
    q3 = q1 + 1
    b3 = random.choice([5, 7])
    r3 = 1
    t3 = q3 * b3 + r3
    f3 = Fraction(t3, b3)

    mc12 = math.lcm(b1, b2)
    sym12 = '<' if f1 < f2 else '>'
    wsym12 = '>' if f1 < f2 else '<'

    noidungcauhoi = ('Cho các số: $A = %s\\dfrac{%s}{%s}$; $B = \\dfrac{%s}{%s}$; $C = %s\\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (q1, r1, b1, t2, b2, q3, r3, b3))

    l1 = [
        ('\\True Viết $A$ dưới dạng phân số và $B$ dưới dạng hỗn số ta được $A = \\dfrac{%s}{%s}$ và $B = %s\\dfrac{%s}{%s}$' % (t1, b1, q1, r2, b2),
         'Đúng. Ta có $A = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$ và $B = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$ (vì $%s = %s \\cdot %s + %s$).' % (q1, b1, r1, b1, t1, b1, t2, b2, q1, r2, b2, t2, q1, b2, r2)),
        ('Viết $A$ dưới dạng phân số ta được $A = \\dfrac{%s}{%s}$' % (q1 * r1 + b1, b1),
         'Sai. $A = %s\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$.' % (q1, r1, b1, q1, b1, r1, b1, t1, b1))
    ]
    l2 = [
        ('\\True So sánh $A$ và $B$ ta được $A %s B$' % (sym12),
         'Đúng. Quy đồng phần phân số với mẫu chung $%s$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$. Vì $%s %s %s$ (hoặc so sánh $%s %s %s$ với tử chung quy đồng) nên $A %s B$.' % (mc12, r1, b1, r1 * (mc12 // b1), mc12, r2, b2, r2 * (mc12 // b2), mc12, r1 * (mc12 // b1), sym12, r2 * (mc12 // b2), t1 * (mc12 // b1), sym12, t2 * (mc12 // b2), sym12)),
        ('So sánh $A$ và $B$ ta được $A %s B$' % (wsym12),
         'Sai. Sau khi quy đồng hai phân số (hoặc hai phần phân số vì cùng phần nguyên $%s$) về mẫu chung $%s$, ta được $A %s B$.' % (q1, mc12, sym12))
    ]
    l3 = [
        ('\\True Số $C$ lớn hơn cả $A$ và $B$ vì phần nguyên của $C$ là $%s$, lớn hơn phần nguyên $%s$ của $A$ và $B$' % (q3, q1),
         'Đúng. Vì $A < %s$ và $B < %s$ trong khi $C = %s + \\dfrac{%s}{%s} > %s$ nên $C > A$ và $C > B$.' % (q3, q3, q3, r3, b3, q3)),
        ('Số $C$ nhỏ hơn $B$ vì mẫu số của $B$ lớn hơn mẫu số phần phân số của $C$' if b2 > b3 else 'Số $C$ nhỏ hơn $A$ vì tử số $%s < %s$' % (t3, t1),
         'Sai. Do $A, B < %s < C$ nên $C$ là số lớn nhất trong ba số.' % (q3))
    ]
    l4 = [
        ('\\True Tổng của hai phân số biểu diễn $A$ và $C$ ở dạng phân số ban đầu có hai mẫu số là $%s$ và $%s$ với mẫu chung nhỏ nhất bằng $%s$' % (b1, b3, math.lcm(b1, b3)),
         'Đúng. Hai phân số là $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ có mẫu số chung nhỏ nhất là $\\text{BCNN}(%s, %s) = %s$.' % (t1, b1, t3, b3, b1, b3, math.lcm(b1, b3))),
        ('Cả ba số $A, B, C$ đều nhỏ hơn $%s$' % (q3),
         'Sai. Số $C = %s\\dfrac{%s}{%s} > %s$.' % (q3, r3, b3, q3))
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
