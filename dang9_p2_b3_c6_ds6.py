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


def bt_dang9_p2_b3_c6_ds6(self):
    # Dạng 9: So sánh và cộng trừ kết quả của hai biểu thức M và N
    while True:
        b1, b2 = random.sample([3, 4, 5, 6], 2)
        d1, d2 = random.sample([3, 4, 5, 6], 2)
        a1 = random.choice([i for i in range(-b1 + 1, b1) if i != 0 and math.gcd(abs(i), b1) == 1])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        c1 = random.choice([i for i in range(1, d1) if math.gcd(i, d1) == 1])
        c2 = random.choice([i for i in range(-d2 + 1, d2) if i != 0 and math.gcd(abs(i), d2) == 1])
        M = Fraction(a1, b1) + Fraction(a2, b2)
        N = Fraction(c1, d1) - Fraction(c2, d2)
        S = M + N
        if M != N and M != 0 and N != 0 and M.denominator > 1 and N.denominator > 1 and S != 0 and S.denominator > 1 and math.lcm(M.denominator, N.denominator) <= 30:
            break

    sym = '>' if M > N else '<'
    mc_mn = math.lcm(M.denominator, N.denominator)
    nm, nn = M.numerator * (mc_mn // M.denominator), N.numerator * (mc_mn // N.denominator)

    noidungcauhoi = ('Cho hai biểu thức $M = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$ và $N = \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a1, b1, a2, b2, c1, d1, c2, d2))

    l1 = [
        ('\\True Giá trị của $M$ (dạng tối giản) bằng $\\dfrac{%s}{%s}$' % (M.numerator, M.denominator),
         'Đúng. Quy đồng mẫu và cộng hai phân số thu được $M = \\dfrac{%s}{%s}$.' % (M.numerator, M.denominator)),
        ('Giá trị của $M$ bằng $\\dfrac{%s}{%s}$' % (-M.numerator, M.denominator),
         'Sai. Giá trị đúng là $M = \\dfrac{%s}{%s}$.' % (M.numerator, M.denominator))
    ]
    l2 = [
        ('\\True Giá trị của $N$ (dạng tối giản) bằng $\\dfrac{%s}{%s}$' % (N.numerator, N.denominator),
         'Đúng. Quy đồng mẫu và trừ hai phân số thu được $N = \\dfrac{%s}{%s}$.' % (N.numerator, N.denominator)),
        ('Giá trị của $N$ bằng $\\dfrac{%s}{%s}$' % (N.numerator + 1, N.denominator),
         'Sai. Giá trị đúng là $N = \\dfrac{%s}{%s}$.' % (N.numerator, N.denominator))
    ]
    l3 = [
        ('\\True So sánh hai biểu thức ta được $M %s N$' % (sym),
         'Đúng. Quy đồng mẫu chung $%s$: $M = \\dfrac{%s}{%s}$ và $N = \\dfrac{%s}{%s}$, vì $%s %s %s$ nên $M %s N$.' % (mc_mn, nm, mc_mn, nn, mc_mn, nm, sym, nn, sym)),
        ('So sánh hai biểu thức ta được $M %s N$' % ('<' if sym == '>' else '>'),
         'Sai. Khi quy đồng mẫu chung $%s$ ta có $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$, nên $M %s N$.' % (mc_mn, nm, mc_mn, sym, nn, mc_mn, sym))
    ]
    l4 = [
        ('\\True Tổng $M + N = \\dfrac{%s}{%s}$' % (S.numerator, S.denominator),
         'Đúng. $M + N = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (M.numerator, M.denominator, N.numerator, N.denominator, nm + nn, mc_mn, S.numerator, S.denominator)),
        ('Tổng $M + N$ luôn bằng $1$',
         'Sai. $M + N = \\dfrac{%s}{%s} \\neq 1$.' % (S.numerator, S.denominator))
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
