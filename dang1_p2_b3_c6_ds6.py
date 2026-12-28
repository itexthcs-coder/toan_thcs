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


def bt_dang1_p2_b3_c6_ds6(self):
    # Dạng 1: Phân tích phép cộng cùng mẫu và khác mẫu (gồm trường hợp đưa mẫu âm về mẫu dương)
    while True:
        m = random.choice([10, 12, 14, 15, 18])
        a1 = random.choice([i for i in range(-m + 1, 0) if math.gcd(abs(i), m) == 1])
        a2 = random.choice([i for i in range(1, m) if math.gcd(i, m) == 1])
        f_same = Fraction(a1 + a2, m)
        if f_same != 0 and math.gcd(abs(a1 + a2), m) > 1 and f_same.denominator > 1:
            break

    while True:
        b1, b2 = random.sample([4, 6, 8, 9, 10, 12], 2)
        mc = math.lcm(b1, b2)
        if mc > 36 or b1 % b2 == 0 or b2 % b1 == 0:
            continue
        p1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        p2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        # p1/(-b1) + p2/b2
        f_diff = Fraction(-p1, b1) + Fraction(p2, b2)
        if f_diff != 0 and f_diff.denominator > 1:
            break

    k1, k2 = mc // b1, mc // b2
    n1, n2 = -p1 * k1, p2 * k2

    noidungcauhoi = ('Cho hai phép tính: $A = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$ và $B = \\dfrac{%s}{-%s} + \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a1, m, a2, m, p1, b1, p2, b2))

    l1 = [
        ('\\True Cộng hai phân số cùng mẫu của $A$ rồi rút gọn tối giản ta được $A = \\dfrac{%s}{%s}$' % (f_same.numerator, f_same.denominator),
         'Đúng. $A = \\dfrac{%s + %s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (a1, a2, m, a1 + a2, m, f_same.numerator, f_same.denominator)),
        ('Giá trị của $A$ bằng $\\dfrac{%s}{%s}$' % (a1 + a2, 2 * m),
         'Sai. Khi cộng hai phân số cùng mẫu ta giữ nguyên mẫu $%s$, không cộng hai mẫu.' % (m))
    ]
    l2 = [
        ('\\True Để tính $B$, trước hết cần viết $\\dfrac{%s}{-%s} = \\dfrac{-%s}{%s}$, sau đó chọn mẫu chung nhỏ nhất là $%s$' % (p1, b1, p1, b1, mc),
         'Đúng. Đưa phân số có mẫu âm về mẫu dương $\\dfrac{-%s}{%s}$, có $\\text{BCNN}(%s, %s) = %s$.' % (p1, b1, b1, b2, mc)),
        ('Mẫu số chung nhỏ nhất dùng để quy đồng $B$ là $%s$' % (mc * 2),
         'Sai. $\\text{BCNN}(%s, %s) = %s < %s$.' % (b1, b2, mc, mc * 2))
    ]
    l3 = [
        ('\\True Sau khi quy đồng và rút gọn, kết quả của phép tính $B$ bằng $\\dfrac{%s}{%s}$' % (f_diff.numerator, f_diff.denominator),
         'Đúng. $B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (n1, mc, n2, mc, n1 + n2, mc, f_diff.numerator, f_diff.denominator)),
        ('Kết quả của phép tính $B$ là $\\dfrac{%s}{%s}$' % (-f_diff.numerator, f_diff.denominator),
         'Sai. Tử số sau quy đồng là $%s + %s = %s$, nên $B = \\dfrac{%s}{%s}$.' % (n1, n2, n1 + n2, f_diff.numerator, f_diff.denominator))
    ]
    sym_ab = '>' if f_same > f_diff else ('<' if f_same < f_diff else '=')
    l4 = [
        ('\\True So sánh kết quả hai phép tính ta được $A %s B$' % (sym_ab),
         'Đúng. Vì $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$ nên $A %s B$.' % (f_same.numerator, f_same.denominator, sym_ab, f_diff.numerator, f_diff.denominator, sym_ab)) if f_same != f_diff else
        ('\\True Kết quả $A$ và $B$ bằng nhau và cùng bằng $\\dfrac{%s}{%s}$' % (f_same.numerator, f_same.denominator),
         'Đúng. Cả hai phép tính đều cho giá trị $\\dfrac{%s}{%s}$.' % (f_same.numerator, f_same.denominator)),
        ('Cả hai giá trị $A$ và $B$ đều lớn hơn $1$',
         'Sai. Trong hai số, chẳng hạn $A = \\dfrac{%s}{%s} < 1$.' % (f_same.numerator, f_same.denominator))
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
