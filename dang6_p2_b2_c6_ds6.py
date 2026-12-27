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

def bt_dang6_p2_b2_c6_ds6(self):
    # Dạng 6: Sắp xếp bốn phân số khác mẫu (có cả âm, dương và chưa tối giản) theo thứ tự
    pools = [
        [(-5, 6), (2, 12), (-3, 4), (4, 8)],        # -5/6 < -3/4 < 1/6 < 1/2
        [(-7, 10), (-12, 15), (3, 15), (1, 2)],     # -4/5 < -7/10 < 1/5 < 1/2
        [(-9, 12), (-5, 8), (6, 24), (2, 3)],       # -3/4 < -5/8 < 1/4 < 2/3
        [(-4, 6), (-5, 9), (3, 9), (5, 6)]          # -2/3 < -5/9 < 1/3 < 5/6
    ]
    raw = random.choice(pools)[:]
    disp = raw[:]
    random.shuffle(disp)
    sorted_inc = sorted(raw, key=lambda x: Fraction(x[0], x[1]))
    sorted_dec = sorted_inc[::-1]

    def fmt_ps(p):
        return '\\dfrac{%s}{%s}' % (p[0], p[1])

    mc = 1
    for t, m in raw:
        fr = Fraction(t, m)
        mc = math.lcm(mc, fr.denominator)

    noidungcauhoi = ('Cho bốn phân số: $%s;\\; %s;\\; %s;\\; %s$. Xét tính đúng, sai của các khẳng định sau:' % (fmt_ps(disp[0]), fmt_ps(disp[1]), fmt_ps(disp[2]), fmt_ps(disp[3])))

    l1 = [
        ('\\True Phân số nhỏ nhất trong bốn phân số đã cho là $%s$' % (fmt_ps(sorted_inc[0])),
         'Đúng. Rút gọn rồi quy đồng về mẫu chung $%s$, tử số của bốn phân số theo thứ tự tăng dần tương ứng với $%s < %s < %s < %s$. Do đó phân số nhỏ nhất là $%s$.' % (mc, int(Fraction(sorted_inc[0][0], sorted_inc[0][1]) * mc), int(Fraction(sorted_inc[1][0], sorted_inc[1][1]) * mc), int(Fraction(sorted_inc[2][0], sorted_inc[2][1]) * mc), int(Fraction(sorted_inc[3][0], sorted_inc[3][1]) * mc), fmt_ps(sorted_inc[0]))),
        ('Phân số nhỏ nhất trong bốn phân số đã cho là $%s$' % (fmt_ps(sorted_inc[1])),
         'Sai. Khi quy đồng về mẫu chung dương $%s$, $%s$ có tử số nhỏ hơn $%s$, nên $%s$ mới là phân số nhỏ nhất.' % (mc, fmt_ps(sorted_inc[0]), fmt_ps(sorted_inc[1]), fmt_ps(sorted_inc[0])))
    ]
    l2 = [
        ('\\True Phân số lớn nhất trong bốn phân số đã cho là $%s$' % (fmt_ps(sorted_inc[-1])),
         'Đúng. Khi quy đồng về mẫu chung dương $%s$, tử số lớn nhất là $%s$, ứng với phân số $%s$.' % (mc, int(Fraction(sorted_inc[-1][0], sorted_inc[-1][1]) * mc), fmt_ps(sorted_inc[-1]))),
        ('Phân số lớn nhất trong bốn phân số đã cho là $%s$' % (fmt_ps(sorted_inc[2])),
         'Sai. Khi quy đồng về mẫu chung dương $%s$, $%s > %s$ nên phân số lớn nhất là $%s$.' % (mc, fmt_ps(sorted_inc[-1]), fmt_ps(sorted_inc[2]), fmt_ps(sorted_inc[-1])))
    ]
    l3 = [
        ('\\True Thứ tự từ bé đến lớn của bốn phân số là: $%s < %s < %s < %s$' % tuple(fmt_ps(x) for x in sorted_inc),
         'Đúng. Sau khi quy đồng về cùng mẫu chung $%s$, so sánh các tử số ta được dãy tăng dần: $%s < %s < %s < %s$.' % (mc, fmt_ps(sorted_inc[0]), fmt_ps(sorted_inc[1]), fmt_ps(sorted_inc[2]), fmt_ps(sorted_inc[3]))),
        ('Thứ tự từ lớn đến bé của bốn phân số là: $%s > %s > %s > %s$' % (fmt_ps(sorted_dec[0]), fmt_ps(sorted_dec[1]), fmt_ps(sorted_dec[3]), fmt_ps(sorted_dec[2])),
         'Sai. Trong hai phân số âm, $%s > %s$, nên thứ tự giảm dần đúng phải là $%s > %s > %s > %s$.' % (fmt_ps(sorted_dec[2]), fmt_ps(sorted_dec[3]), fmt_ps(sorted_dec[0]), fmt_ps(sorted_dec[1]), fmt_ps(sorted_dec[2]), fmt_ps(sorted_dec[3])))
    ]
    l4 = [
        ('\\True Cả hai phân số âm trong bốn phân số trên đều nhỏ hơn $-\\dfrac{1}{2}$',
         'Đúng. Hai phân số âm là $%s$ và $%s$ đều nhỏ hơn $-\\dfrac{1}{2}$ (vì với mẫu chung $%s$, các tử số đều nhỏ hơn $-%s$).' % (fmt_ps(sorted_inc[0]), fmt_ps(sorted_inc[1]), mc, mc // 2)),
        ('Tổng số phân số có giá trị dương nhỏ hơn $1$ trong bốn phân số trên chỉ có $1$ phân số' if Fraction(sorted_inc[3][0], sorted_inc[3][1]) < 1 else 'Có $3$ phân số lớn hơn $1$',
         'Sai. Có $2$ phân số dương là $%s$ và $%s$, và cả hai đều nhỏ hơn $1$.' % (fmt_ps(sorted_inc[2]), fmt_ps(sorted_inc[3])))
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
