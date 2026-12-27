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

def bt_dang2_p2_b2_c6_ds6(self):
    # Dạng 2: Rút gọn rồi quy đồng mẫu ba phân số và sắp xếp thứ tự
    cfgs = [
        ((1, 5), (4, 120), (-50, 60)),      # 1/5, 1/30, -5/6 -> MC=30: 6/30, 1/30, -25/30
        ((1, 4), (6, 90), (-30, 45)),       # 1/4, 1/15, -2/3 -> MC=60: 15/60, 4/60, -40/60
        ((1, 3), (3, 72), (-36, 48)),       # 1/3, 1/24, -3/4 -> MC=24: 8/24, 1/24, -18/24
        ((1, 6), (5, 120), (-20, 50))       # 1/6, 1/24, -2/5 -> MC=120: 20/120, 5/120, -48/120
    ]
    p1, p2, p3 = random.choice(cfgs)
    f1 = Fraction(p1[0], p1[1])
    f2 = Fraction(p2[0], p2[1])
    f3 = Fraction(p3[0], p3[1])
    mc = math.lcm(f1.denominator, math.lcm(f2.denominator, f3.denominator))
    t1_m = f1.numerator * (mc // f1.denominator)
    t2_m = f2.numerator * (mc // f2.denominator)
    t3_m = f3.numerator * (mc // f3.denominator)

    noidungcauhoi = ('Cho ba phân số: $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (p1[0], p1[1], p2[0], p2[1], p3[0], p3[1]))

    l1 = [
        ('\\True Rút gọn phân số thứ hai và phân số thứ ba ta được $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (f2.numerator, f2.denominator, f3.numerator, f3.denominator),
         'Đúng. Ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn cho $%s$) và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn cho $%s$).' % (p2[0], p2[1], f2.numerator, f2.denominator, p2[0], p3[0], p3[1], f3.numerator, f3.denominator, abs(p3[0]) // abs(f3.numerator))),
        ('Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ đều đã tối giản' % (p2[0], p2[1], p3[0], p3[1]),
         'Sai. Phân số $\\dfrac{%s}{%s}$ rút gọn được thành $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ rút gọn được thành $\\dfrac{%s}{%s}$.' % (p2[0], p2[1], f2.numerator, f2.denominator, p3[0], p3[1], f3.numerator, f3.denominator))
    ]
    l2 = [
        ('\\True Sau khi rút gọn, mẫu số chung nhỏ nhất của cả ba phân số là $%s$' % (mc),
         'Đúng. Các mẫu số sau rút gọn là $%s, %s, %s$, có $\\text{BCNN}(%s, %s, %s) = %s$.' % (f1.denominator, f2.denominator, f3.denominator, f1.denominator, f2.denominator, f3.denominator, mc)),
        ('Sau khi rút gọn, mẫu số chung nhỏ nhất của cả ba phân số là $%s$' % (f1.denominator * f2.denominator * f3.denominator),
         'Sai. Tích các mẫu số bằng $%s$, lớn hơn mẫu chung nhỏ nhất là $\\text{BCNN}(%s, %s, %s) = %s$.' % (f1.denominator * f2.denominator * f3.denominator, f1.denominator, f2.denominator, f3.denominator, mc))
    ]
    l3 = [
        ('\\True Quy đồng về mẫu chung $%s$, ba phân số lần lượt trở thành $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (mc, t1_m, mc, t2_m, mc, t3_m, mc),
         'Đúng. Ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (f1.numerator, f1.denominator, t1_m, mc, f2.numerator, f2.denominator, t2_m, mc, f3.numerator, f3.denominator, t3_m, mc)),
        ('Quy đồng về mẫu chung $%s$, ba phân số lần lượt là $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (mc, t1_m, mc, t2_m, mc, -t3_m, mc),
         'Sai. Phân số $\\dfrac{%s}{%s}$ mang dấu âm nên tử số sau khi quy đồng phải là $%s$ (không phải $%s$).' % (p3[0], p3[1], t3_m, -t3_m))
    ]
    l4 = [
        ('\\True Sắp xếp ba phân số theo thứ tự từ bé đến lớn ta được: $\\dfrac{%s}{%s} < \\dfrac{%s}{%s} < \\dfrac{%s}{%s}$' % (p3[0], p3[1], p2[0], p2[1], p1[0], p1[1]),
         'Đúng. Vì $%s < %s < %s$ nên $\\dfrac{%s}{%s} < \\dfrac{%s}{%s} < \\dfrac{%s}{%s}$, hay $\\dfrac{%s}{%s} < \\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.' % (t3_m, t2_m, t1_m, t3_m, mc, t2_m, mc, t1_m, mc, p3[0], p3[1], p2[0], p2[1], p1[0], p1[1])),
        ('Trong ba phân số trên, phân số nhỏ nhất là $\\dfrac{%s}{%s}$' % (p2[0], p2[1]),
         'Sai. Phân số $\\dfrac{%s}{%s}$ âm (nhỏ hơn $0$) còn $\\dfrac{%s}{%s}$ dương, nên $\\dfrac{%s}{%s}$ là phân số nhỏ nhất.' % (p3[0], p3[1], p2[0], p2[1], p3[0], p3[1]))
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
