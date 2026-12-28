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


def bt_dang3_p2_b3_c6_ds6(self):
    # Dạng 3: Phân tích tính hợp lý biểu thức A = a1/b1 + a2/b2 + a3/b1 + a4/b2
    while True:
        b1, b2 = random.sample([7, 9, 11, 13], 2)
        a1 = random.choice([i for i in range(-b1 + 1, 0) if math.gcd(abs(i), b1) == 1])
        a3 = b1 - a1 if random.random() < 0.5 else -a1
        if a3 == 0 or math.gcd(abs(a3), b1) != 1:
            a3 = -a1
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        a4 = random.choice([i for i in range(-2 * b2, -1) if math.gcd(abs(i), b2) == 1])
        g1 = Fraction(a1 + a3, b1)
        g2 = Fraction(a2 + a4, b2)
        tot = g1 + g2
        if g2 != 0 and g2.denominator > 1 and tot != 0 and tot.denominator > 1:
            break

    g1_s = str(g1.numerator) if g1.denominator == 1 else '\\dfrac{%s}{%s}' % (g1.numerator, g1.denominator)
    g2_s = '\\dfrac{%s}{%s}' % (g2.numerator, g2.denominator)
    tot_s = '\\dfrac{%s}{%s}' % (tot.numerator, tot.denominator)
    opp_tot_s = '\\dfrac{%s}{%s}' % (-tot.numerator, tot.denominator)

    noidungcauhoi = ('Cho biểu thức $A = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a1, b1, a2, b2, a3, b1, a4, b2))

    l1 = [
        ('\\True Áp dụng tính chất giao hoán và kết hợp, ta có $A = \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) + \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right)$' % (a1, b1, a3, b1, a2, b2, a4, b2),
         'Đúng. Đổi chỗ và nhóm các phân số có cùng mẫu số để tính thuận tiện hơn.'),
        ('Khi nhóm các phân số cùng mẫu, ta được $A = \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) + \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right)$' % (a1, b1, a2, b2, a3, b1, a4, b2),
         'Sai. Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ không cùng mẫu, cần nhóm $\\dfrac{%s}{%s}$ với $\\dfrac{%s}{%s}$.' % (a1, b1, a2, b2, a1, b1, a3, b1))
    ]
    l2 = [
        ('\\True Tổng của hai phân số có mẫu $%s$ bằng $%s$' % (b1, g1_s),
         'Đúng. $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s$.' % (a1, b1, a3, b1, a1 + a3, b1, g1_s)),
        ('Tổng của hai phân số có mẫu $%s$ bằng $%s$' % (b1, 2 if g1 == 0 else 0),
         'Sai. $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = %s$.' % (a1, b1, a3, b1, g1_s))
    ]
    l3 = [
        ('\\True Tổng của hai phân số có mẫu $%s$ bằng $%s$' % (b2, g2_s),
         'Đúng. $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s + (%s)}{%s} = %s$.' % (a2, b2, a4, b2, a2, a4, b2, g2_s)),
        ('Tổng của hai phân số có mẫu $%s$ bằng $\\dfrac{%s}{%s}$' % (b2, a2 - a4, b2),
         'Sai. Phép cộng hai tử số là $%s + (%s) = %s$, nên tổng bằng $%s$.' % (a2, a4, a2 + a4, g2_s))
    ]
    l4 = [
        ('\\True Giá trị của biểu thức $A$ là $%s$' % (tot_s),
         'Đúng. $A = %s + \\left(%s\\right) = %s$.' % (g1_s, g2_s, tot_s)),
        ('Giá trị của biểu thức $A$ là $%s$' % (opp_tot_s),
         'Sai. Kết quả đúng là $A = %s$.' % (tot_s))
    ]

    while True:
        ds = [random.choice(l1), random.choice(l2), random.choice(l3), random.choice(l4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True ')) <= 3:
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
