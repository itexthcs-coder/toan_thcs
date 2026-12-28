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


def bt_dang5_p2_b3_c6_ds6(self):
    # Dạng 5: Phân tích biểu thức k - a/b - c/d (tính từng bước, quy đồng, so sánh với 1)
    while True:
        k = random.randint(2, 4)
        b, d = random.sample([3, 4, 5, 6], 2)
        mc = math.lcm(b, d)
        a = random.choice([i for i in range(1, b) if math.gcd(i, b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        sum_sub = Fraction(a, b) + Fraction(c, d)
        res = Fraction(k, 1) - sum_sub
        wrong_assoc = Fraction(k, 1) - Fraction(a, b) + Fraction(c, d)
        if res.denominator > 1 and sum_sub.denominator > 1 and wrong_assoc.denominator > 1:
            break

    n_a = a * (mc // b)
    n_c = c * (mc // d)

    noidungcauhoi = ('Cho biểu thức $K = %s - \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (k, a, b, c, d))

    l1 = [
        ('\\True Có thể tính bằng cách gộp hai phân số trừ đi: $K = %s - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right)$' % (k, a, b, c, d),
         'Đúng. Trừ liên tiếp hai số bằng trừ đi tổng của hai số đó.'),
        ('Biểu thức $K$ có thể viết thành $K = %s - \\left(\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right)$' % (k, a, b, c, d),
         'Sai. Khi đặt dấu $-$ trước ngoặc phải đổi dấu thành phép cộng bên trong ngoặc: $%s - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right)$.' % (k, a, b, c, d))
    ]
    l2 = [
        ('\\True Tổng của hai phân số $\\dfrac{%s}{%s} + \\dfrac{%s}{%s}$ bằng $\\dfrac{%s}{%s}$' % (a, b, c, d, sum_sub.numerator, sum_sub.denominator),
         'Đúng. Quy đồng mẫu chung $%s$: $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (mc, n_a, mc, n_c, mc, n_a + n_c, mc, sum_sub.numerator, sum_sub.denominator)),
        ('Tổng $\\dfrac{%s}{%s} + \\dfrac{%s}{%s}$ bằng $\\dfrac{%s}{%s}$' % (a, b, c, d, a + c, b + d),
         'Sai. Không được cộng tử với tử và mẫu với mẫu khi khác mẫu số.')
    ]
    l3 = [
        ('\\True Giá trị của $K$ bằng $\\dfrac{%s}{%s}$' % (res.numerator, res.denominator),
         'Đúng. $K = %s - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (k, sum_sub.numerator, sum_sub.denominator, res.numerator, res.denominator)),
        ('Giá trị của $K$ bằng $\\dfrac{%s}{%s}$' % (wrong_assoc.numerator, wrong_assoc.denominator),
         'Sai. Kết quả đúng là $K = \\dfrac{%s}{%s}$.' % (res.numerator, res.denominator))
    ]
    l4 = [
        ('\\True Giá trị của $K$ lớn hơn $1$' if res > 1 else '\\True Giá trị của $K$ nhỏ hơn $1$',
         'Đúng. Vì $%s %s %s$ nên $\\dfrac{%s}{%s} %s 1$.' % (res.numerator, '>' if res > 1 else '<', res.denominator, res.numerator, res.denominator, '>' if res > 1 else '<')),
        ('Giá trị của $K$ là một số âm',
         'Sai. Vì $\\dfrac{%s}{%s} < 2 \\le %s$ nên $K > 0$.' % (sum_sub.numerator, sum_sub.denominator, k))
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
