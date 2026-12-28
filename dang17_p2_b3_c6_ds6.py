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


def bt_dang17_p2_b3_c6_ds6(self):
    # Dạng 17: Bài toán thực tế phân chia tiền lương chi tiêu, biếu bố mẹ và tiết kiệm
    while True:
        b1, b2 = random.sample([3, 4, 5, 6, 8, 10], 2)
        a1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        f1 = Fraction(a1, b1)
        f2 = Fraction(a2, b2)
        f_spent = f1 + f2
        f_rem = Fraction(1, 1) - f_spent
        if Fraction(1, 4) <= f_rem <= Fraction(1, 2) and f_spent.denominator > 1 and f_rem.denominator > 1 and f1 != f2:
            break

    mc = math.lcm(b1, b2)
    f_diff = abs(f1 - f2)
    more_use = 'chi tiêu trong tháng' if f1 > f2 else 'mua quà biếu bố mẹ'

    noidungcauhoi = ('Chị Lan mới đi làm và nhận được tháng lương đầu tiên. Chị dùng $\\dfrac{%s}{%s}$ số tiền lương để chi tiêu trong tháng và dành $\\dfrac{%s}{%s}$ số tiền lương để mua quà biếu bố mẹ, số tiền còn lại chị gửi tiết kiệm. Xét tính đúng, sai của các khẳng định sau:' % (a1, b1, a2, b2))

    l1 = [
        ('\\True Tổng số phần tiền lương chị Lan đã sử dụng (chi tiêu và mua quà) là $\\dfrac{%s}{%s}$ số tiền lương' % (f_spent.numerator, f_spent.denominator),
         'Đúng. $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (số tiền lương).' % (a1, b1, a2, b2, f_spent.numerator, f_spent.denominator)),
        ('Tổng số phần tiền lương đã sử dụng chiếm $\\dfrac{%s}{%s}$ số tiền lương' % (a1 + a2, b1 + b2),
         'Sai. Phải quy đồng mẫu chung $%s$, được $\\dfrac{%s}{%s}$.' % (mc, f_spent.numerator, f_spent.denominator))
    ]
    l2 = [
        ('\\True Số phần tiền lương còn lại chị Lan gửi tiết kiệm là $\\dfrac{%s}{%s}$ số tiền lương' % (f_rem.numerator, f_rem.denominator),
         'Đúng. $1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (số tiền lương).' % (f_spent.numerator, f_spent.denominator, f_rem.numerator, f_rem.denominator)),
        ('Số phần tiền lương gửi tiết kiệm là $\\dfrac{%s}{%s}$ số tiền lương' % (f_rem.numerator + 1, f_rem.denominator),
         'Sai. Phần tiền còn lại là $1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (f_spent.numerator, f_spent.denominator, f_rem.numerator, f_rem.denominator))
    ]
    l3 = [
        ('\\True Chị Lan dành phần tiền cho việc %s nhiều hơn khoản còn lại trong hai khoản đã dùng' % (more_use),
         'Đúng. Vì $|\\dfrac{%s}{%s} - \\dfrac{%s}{%s}| = \\dfrac{%s}{%s} > 0$, nên phần dành cho %s lớn hơn.' % (a1, b1, a2, b2, f_diff.numerator, f_diff.denominator, more_use)),
        ('Số tiền gửi tiết kiệm chiếm hơn một nửa tháng lương',
         'Sai. Vì phần gửi tiết kiệm bằng $\\dfrac{%s}{%s} \\le \\dfrac{1}{2}$.' % (f_rem.numerator, f_rem.denominator))
    ]
    l4 = [
        ('\\True Khoản tiền %s nhiều hơn khoản còn lại đúng $\\dfrac{%s}{%s}$ số tiền lương' % (more_use, f_diff.numerator, f_diff.denominator),
         'Đúng. Hiệu hai phần là $\\left|\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right| = \\dfrac{%s}{%s}$ (số tiền lương).' % (a1, b1, a2, b2, f_diff.numerator, f_diff.denominator)),
        ('Tổng ba khoản (chi tiêu, mua quà và tiết kiệm) lớn hơn $1$',
         'Sai. Toàn bộ tiền lương là $1$ đơn vị, nên tổng ba khoản bằng đúng $1$.')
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
