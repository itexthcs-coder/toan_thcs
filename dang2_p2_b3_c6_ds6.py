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


def bt_dang2_p2_b3_c6_ds6(self):
    # Dạng 2: Phân tích số đối của các phân số dạng mẫu âm, chưa tối giản và số đối của tổng
    while True:
        b1 = random.choice([4, 5, 6, 7, 8])
        a1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        b2 = random.choice([x for x in [3, 4, 5, 6, 8] if x != b1])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        f_sum = Fraction(-a1, b1) + Fraction(a2, b2)
        if f_sum != 0 and f_sum.denominator > 1:
            break

    k1 = random.choice([2, 3])
    A_t, A_m = a1 * k1, -b1 * k1
    f_opp = -f_sum

    noidungcauhoi = ('Cho các phân số $P = \\dfrac{%s}{%s}$ và $Q = \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (A_t, A_m, a2, b2))

    l1 = [
        ('\\True Số đối của phân số $P$ là $\\dfrac{%s}{%s}$' % (a1, b1),
         'Đúng. Ta có $P = \\dfrac{%s}{%s} = \\dfrac{-%s}{%s}$, nên số đối của $P$ là $\\dfrac{%s}{%s}$.' % (A_t, A_m, a1, b1, a1, b1)),
        ('Số đối của phân số $P$ là $\\dfrac{-%s}{%s}$' % (a1, b1),
         'Sai. $\\dfrac{-%s}{%s} = P$, tổng của chúng là $2P \\neq 0$, nên số đối của $P$ phải là $\\dfrac{%s}{%s}$.' % (a1, b1, a1, b1))
    ]
    l2 = [
        ('\\True Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{-%s}{-%s}$ đều là số đối của phân số $\\dfrac{-%s}{%s}$' % (a2, b2, a2, b2, a2, b2),
         'Đúng. Vì $\\dfrac{%s}{%s} = \\dfrac{-%s}{-%s}$ và tổng với $\\dfrac{-%s}{%s}$ đều bằng $0$.' % (a2, b2, a2, b2, a2, b2)),
        ('Phân số $Q = \\dfrac{%s}{%s}$ có số đối là $\\dfrac{-%s}{-%s}$' % (a2, b2, a2, b2),
         'Sai. Vì $\\dfrac{-%s}{-%s} = \\dfrac{%s}{%s} = Q > 0$, không đối nhau với $Q$.' % (a2, b2, a2, b2))
    ]
    l3 = [
        ('\\True Tổng $P + Q = \\dfrac{%s}{%s}$, do đó số đối của tổng $P + Q$ là $\\dfrac{%s}{%s}$' % (f_sum.numerator, f_sum.denominator, f_opp.numerator, f_opp.denominator),
         'Đúng. $P + Q = \\dfrac{-%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$, nên số đối của $P + Q$ là $\\dfrac{%s}{%s}$.' % (a1, b1, a2, b2, f_sum.numerator, f_sum.denominator, f_opp.numerator, f_opp.denominator)),
        ('Số đối của tổng $P + Q$ bằng $\\dfrac{%s}{%s}$' % (f_sum.numerator, f_sum.denominator),
         'Sai. $P + Q = \\dfrac{%s}{%s}$ nên số đối của tổng là $\\dfrac{%s}{%s}$.' % (f_sum.numerator, f_sum.denominator, f_opp.numerator, f_opp.denominator))
    ]
    l4 = [
        ('\\True Tổng của phân số $P$, số đối của $P$ và phân số $Q$ đúng bằng $Q$',
         'Đúng. Vì $P + (-P) = 0$ nên $P + (-P) + Q = 0 + Q = Q$.'),
        ('Số đối của hiệu $Q - P$ bằng $Q - P$',
         'Sai. Hiệu $Q - P = \\dfrac{%s}{%s} - \\left(\\dfrac{-%s}{%s}\\right) > 0$, nên số đối của $Q - P$ phải là số âm (khác $Q - P$).' % (a2, b2, a1, b1))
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
