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

def bt_dang9_p2_b1_c6_ds6(self):
    # Dạng 9: Tìm tất cả các số nguyên x thỏa mãn x/b = c/x (Vận dụng tích x^2 = k^2)
    triples = [(2, 8, 4), (3, 12, 6), (4, 9, 6), (2, 18, 6), (3, 27, 9), (4, 16, 8), (5, 20, 10)]
    b, c, k = random.choice(triples)
    if random.choice([True, False]):
        b_s, c_s = b, c
    else:
        b_s, c_s = -b, -c

    noidungcauhoi = ('Cho số nguyên $x$ thỏa mãn đẳng thức hai phân số $\\dfrac{x}{%s} = \\dfrac{%s}{x}$ (với $x \\neq 0$). Xét tính đúng, sai của các khẳng định sau:' % (b_s, c_s))

    l1 = [
        ('\\True Từ quy tắc bằng nhau của hai phân số, ta suy ra $x \\cdot x = %s$' % (k * k),
         'Đúng. Nhân chéo từ $\\dfrac{x}{%s} = \\dfrac{%s}{x}$ ta được $x \\cdot x = (%s) \\cdot (%s) = %s$.' % (b_s, c_s, b_s, c_s, k * k)),
        ('Từ đẳng thức trên, ta suy ra $2 \\cdot x = %s$' % (b_s + c_s),
         'Sai. Theo quy tắc bằng nhau phải nhân chéo hai phân số được $x \\cdot x = %s$, không phải $2x$.' % (k * k))
    ]
    l2 = [
        ('\\True Có đúng $2$ giá trị nguyên của $x$ thỏa mãn đẳng thức đã cho là $x = %s$ và $x = -%s$' % (k, k),
         'Đúng. Vì $%s \\cdot %s = %s$ và $(-%s) \\cdot (-%s) = %s$ nên cả $x = %s$ và $x = -%s$ đều thỏa mãn.' % (k, k, k * k, k, k, k * k, k, k)),
        ('Chỉ có duy nhất một số nguyên thỏa mãn là $x = %s$' % (k),
         'Sai. Ngoài $x = %s$, giá trị $x = -%s$ cũng thỏa mãn vì $(-%s) \\cdot (-%s) = %s$.' % (k, k, k, k, k * k))
    ]
    l3 = [
        ('\\True Tổng của tất cả các số nguyên $x$ tìm được bằng $0$',
         'Đúng. Hai giá trị nguyên thỏa mãn là $%s$ và $-%s$, là hai số đối nhau nên có tổng bằng $%s + (-%s) = 0$.' % (k, k, k, k)),
        ('Tổng của tất cả các số nguyên $x$ tìm được bằng $%s$' % (2 * k),
         'Sai. Có hai giá trị đối nhau là $%s$ và $-%s$ nên tổng của chúng bằng $0$.' % (k, k))
    ]
    l4 = [
        ('\\True Với $x = -%s$, phân số $\\dfrac{x}{%s}$ và phân số $\\dfrac{%s}{x}$ đều cùng bằng $\\dfrac{%s}{%s}$' % (k, b_s, c_s, Fraction(-k, b_s).numerator, Fraction(-k, b_s).denominator),
         'Đúng. Thay $x = -%s$ vào hai phân số: $\\dfrac{-%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{-%s} = \\dfrac{%s}{%s}$, hoàn toàn bằng nhau.' % (k, k, b_s, Fraction(-k, b_s).numerator, Fraction(-k, b_s).denominator, c_s, k, Fraction(c_s, -k).numerator, Fraction(c_s, -k).denominator)),
        ('Nếu $x$ là số nguyên âm thì phân số $\\dfrac{x}{%s}$ không thể bằng phân số $\\dfrac{%s}{x}$' % (b_s, c_s),
         'Sai. Khi $x = -%s$, kiểm tra hai phân số đều rút gọn về cùng giá trị $\\dfrac{%s}{%s}$.' % (k, Fraction(-k, b_s).numerator, Fraction(-k, b_s).denominator))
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
