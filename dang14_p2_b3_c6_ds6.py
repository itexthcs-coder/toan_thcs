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


def bt_dang14_p2_b3_c6_ds6(self):
    # Dạng 14: Cộng và trừ hai hỗn số dương
    while True:
        b1, b2 = random.sample([3, 4, 5, 6, 8], 2)
        q1 = random.randint(2, 5)
        q2 = random.randint(1, q1 - 1)
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        r2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        f1 = Fraction(q1 * b1 + r1, b1)
        f2 = Fraction(q2 * b2 + r2, b2)
        f_sum = f1 + f2
        f_diff = f1 - f2
        if f_sum.denominator > 1 and f_diff.denominator > 1 and f_diff > 1:
            break

    qs, rs = f_sum.numerator // f_sum.denominator, f_sum.numerator % f_sum.denominator
    qd, rd = f_diff.numerator // f_diff.denominator, f_diff.numerator % f_diff.denominator

    noidungcauhoi = ('Cho hai hỗn số dương $A = %s\\dfrac{%s}{%s}$ và $B = %s\\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (q1, r1, b1, q2, r2, b2))

    l1 = [
        ('\\True Đổi sang phân số ta được $A = \\dfrac{%s}{%s}$ và $B = \\dfrac{%s}{%s}$' % (f1.numerator, f1.denominator, f2.numerator, f2.denominator),
         'Đúng. $A = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$ và $B = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$.' % (q1, b1, r1, b1, f1.numerator, b1, q2, b2, r2, b2, f2.numerator, b2)),
        ('Đổi sang phân số ta được $A = \\dfrac{%s}{%s}$' % (q1 + r1, b1),
         'Sai. $A = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$.' % (q1, b1, r1, b1, f1.numerator, b1))
    ]
    l2 = [
        ('\\True Tổng $A + B$ viết dưới dạng phân số tối giản bằng $\\dfrac{%s}{%s}$' % (f_sum.numerator, f_sum.denominator),
         'Đúng. $A + B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (f1.numerator, b1, f2.numerator, b2, f_sum.numerator, f_sum.denominator)),
        ('Tổng $A + B$ viết dưới dạng hỗn số dương là $%s\\dfrac{%s}{%s}$' % (qs + 1, rs, f_sum.denominator),
         'Sai. Tổng đúng viết dạng hỗn số là $%s\\dfrac{%s}{%s}$.' % (qs, rs, f_sum.denominator))
    ]
    l3 = [
        ('\\True Hiệu $A - B$ viết dưới dạng hỗn số dương bằng $%s\\dfrac{%s}{%s}$' % (qd, rd, f_diff.denominator),
         'Đúng. $A - B = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$.' % (f1.numerator, b1, f2.numerator, b2, f_diff.numerator, f_diff.denominator, qd, rd, f_diff.denominator)),
        ('Hiệu $A - B$ có giá trị nhỏ hơn $1$',
         'Sai. Vì $A - B = %s\\dfrac{%s}{%s} > 1$.' % (qd, rd, f_diff.denominator))
    ]
    l4 = [
        ('\\True Nếu cộng phần nguyên với phần nguyên, phần phân số với phần phân số trong phép tính $A + B$ thì phần phân số thu được vẫn giống phép đổi sang phân số: $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$' % (r1, b1, r2, b2, qs - (q1 + q2), rs, f_sum.denominator) if Fraction(r1, b1) + Fraction(r2, b2) > 1 else
         '\\True Khi cộng $A + B$, phần phân số $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ nhỏ hơn $1$ nên $A + B = %s\\dfrac{%s}{%s}$' % (r1, b1, r2, b2, rs, f_sum.denominator, qs, rs, f_sum.denominator),
         'Đúng. Tách phần nguyên và phần phân số cộng riêng rồi gộp lại vẫn cho đúng kết quả $%s\\dfrac{%s}{%s}$.' % (qs, rs, f_sum.denominator)),
        ('Phép tính $(A + B) - (A - B)$ cho kết quả bằng $A$',
         'Sai. $(A + B) - (A - B) = 2B = \\dfrac{%s}{%s}$.' % ((2 * f2).numerator, (2 * f2).denominator))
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
