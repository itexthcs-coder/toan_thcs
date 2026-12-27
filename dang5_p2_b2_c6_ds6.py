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

def bt_dang5_p2_b2_c6_ds6(self):
    # Dạng 5: So sánh các cặp phân số không cùng mẫu (kết hợp quy đồng và rút gọn)
    # Cap A: -7/12 va -11/18 (hoac cac cap tuong tu)
    pairs_a = [((-7, 12), (-11, 18)), ((-5, 8), (-7, 12)), ((-5, 12), (-7, 18)), ((7, 10), (11, 15)), ((5, 6), (7, 8))]
    (a1, b1), (a2, b2) = random.choice(pairs_a)
    mc_a = math.lcm(b1, b2)
    f_a1 = Fraction(a1, b1)
    f_a2 = Fraction(a2, b2)
    sym_a = '>' if f_a1 > f_a2 else '<'
    wsym_a = '<' if f_a1 > f_a2 else '>'

    # Cap B: bang nhau nhung viet chua toi gian (nhu 3/20 va 6/15 hoac 6/15 va 8/20)
    b_pools = [((6, 15), (8, 20)), ((9, 12), (12, 16)), ((-6, 10), (-9, 15)), ((10, 25), (14, 35))]
    (c1, d1), (c2, d2) = random.choice(b_pools)
    fc = Fraction(c1, d1)

    noidungcauhoi = ('Xét tính đúng, sai của các kết quả so sánh hai phân số dưới đây:')

    l1 = [
        ('\\True $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$' % (a1, b1, sym_a, a2, b2),
         'Đúng. Quy đồng với mẫu chung $%s$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$. Vì $%s %s %s$ nên $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.' % (mc_a, a1, b1, a1 * (mc_a // b1), mc_a, a2, b2, a2 * (mc_a // b2), mc_a, a1 * (mc_a // b1), sym_a, a2 * (mc_a // b2), a1, b1, sym_a, a2, b2)),
        ('$\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$' % (a1, b1, wsym_a, a2, b2),
         'Sai. Quy đồng về mẫu chung $%s$ được $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$, so sánh tử số ta có $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.' % (mc_a, a1 * (mc_a // b1), mc_a, a2 * (mc_a // b2), mc_a, a1, b1, sym_a, a2, b2))
    ]
    l2 = [
        ('\\True $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ vì cả hai phân số đều rút gọn bằng $\\dfrac{%s}{%s}$' % (c1, d1, c2, d2, fc.numerator, fc.denominator),
         'Đúng. Ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$, nên hai phân số bằng nhau.' % (c1, d1, fc.numerator, fc.denominator, c2, d2, fc.numerator, fc.denominator)),
        ('$\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$ vì $%s < %s$' % (c1, d1, c2, d2, c1, c2),
         'Sai. Hai phân số chưa cùng mẫu; khi rút gọn cả hai đều bằng $\\dfrac{%s}{%s}$ nên chúng bằng nhau.' % (fc.numerator, fc.denominator))
    ]
    # Cap C: -1/8 va -5/24 -> -3/24 > -5/24
    c_k = random.choice([2, 3, 4])
    x3, y3 = random.choice([-1, -2]), random.choice([5, 7, 9])
    # x3/y3 vs (x3*c_k - 1) / (y3*c_k)
    m3_1, m3_2 = y3, y3 * c_k
    t3_1, t3_2 = x3, x3 * c_k - 1
    l3 = [
        ('\\True $\\dfrac{%s}{%s} > \\dfrac{%s}{%s}$' % (t3_1, m3_1, t3_2, m3_2),
         'Đúng. Quy đồng về mẫu chung $%s$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$. Vì $%s > %s$ nên $\\dfrac{%s}{%s} > \\dfrac{%s}{%s}$.' % (m3_2, t3_1, m3_1, t3_1 * c_k, m3_2, t3_1 * c_k, t3_2, t3_1, m3_1, t3_2, m3_2)),
        ('$\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$' % (t3_1, m3_1, t3_2, m3_2),
         'Sai. Quy đồng về mẫu chung $%s$ ta được $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$, có $%s > %s$ nên $\\dfrac{%s}{%s} > \\dfrac{%s}{%s}$.' % (m3_2, t3_1 * c_k, m3_2, t3_2, m3_2, t3_1 * c_k, t3_2, t3_1, m3_1, t3_2, m3_2))
    ]
    # Cap D: (a_pos / b_neg) vs (-a_pos2 / b_neg2) -> mot am, mot duong
    d_n1, d_m1 = random.choice([3, 5, 7]), random.choice([11, 13])
    d_n2, d_m2 = random.choice([4, 6]), random.choice([17, 19])
    l4 = [
        ('\\True $\\dfrac{-%s}{-%s} > \\dfrac{%s}{-%s}$' % (d_n1, d_m1, d_n2, d_m2),
         'Đúng. Vì $\\dfrac{-%s}{-%s} = \\dfrac{%s}{%s} > 0$ còn $\\dfrac{%s}{-%s} = \\dfrac{-%s}{%s} < 0$.' % (d_n1, d_m1, d_n1, d_m1, d_n2, d_m2, d_n2, d_m2)),
        ('$\\dfrac{-%s}{-%s} < \\dfrac{%s}{-%s}$' % (d_n1, d_m1, d_n2, d_m2),
         'Sai. Phân số $\\dfrac{-%s}{-%s} = \\dfrac{%s}{%s} > 0$, luôn lớn hơn phân số âm $\\dfrac{%s}{-%s}$.' % (d_n1, d_m1, d_n1, d_m1, d_n2, d_m2))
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
