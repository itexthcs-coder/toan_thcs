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

def bt_dang19_p2_b1_c6_ds6(self):
    # Dạng 19: Bài toán thực tế tiến độ sửa chữa đoạn đường dài L km (TikZ sơ đồ đoạn thẳng)
    L = random.choice([30, 36, 40, 45, 48])
    d1 = random.choice([10, 12, 15, 18])
    d2 = random.choice([8, 9, 10, 12])
    while d1 + d2 >= L:
        d1 = 12
        d2 = 9
    d_rem = L - d1 - d2

    f1 = Fraction(d1, L)
    f_done = Fraction(d1 + d2, L)
    f_rem = Fraction(d_rem, L)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1.2pt] (0,0)--(8.4,0);\n'
        '\\draw[line width=1pt] (0,-0.15)--(0,0.15) (2.9,-0.15)--(2.9,0.15) (5.8,-0.15)--(5.8,0.15) (8.4,-0.15)--(8.4,0.15);\n'
        '\\node[above] at (1.45,0.12) {Tuần $1$: $%s\\text{ km}$};\n'
        '\\node[above] at (4.35,0.12) {Tuần $2$: $%s\\text{ km}$};\n'
        '\\node[above] at (7.1,0.12) {Còn lại};\n'
        '\\draw[<->, thin] (0,-0.45)--(8.4,-0.45) node[midway, below] {Cả đoạn đường $%s\\text{ km}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d1, d2, L)
    )

    noidungcauhoi = ('Một đội công nhân nhận sửa chữa một đoạn đường dài $%s\\text{ km}$. Trong tuần thứ nhất đội sửa được $%s\\text{ km}$, tuần thứ hai đội sửa thêm được $%s\\text{ km}$ (như sơ đồ minh họa). Xét tính đúng, sai của các khẳng định sau:\n%s' % (L, d1, d2, tikz))

    l1 = [
        ('\\True Trong tuần thứ nhất, đội đã sửa được $\\dfrac{%s}{%s}$ cả đoạn đường' % (f1.numerator, f1.denominator),
         'Đúng. Tỉ số phần đường sửa được trong tuần thứ nhất là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ cả đoạn đường.' % (d1, L, f1.numerator, f1.denominator)),
        ('Trong tuần thứ nhất, đội sửa được $\\dfrac{%s}{%s}$ cả đoạn đường' % (f1.denominator, f1.numerator),
         'Sai. Phần đường sửa được trong tuần thứ nhất là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ cả đoạn đường.' % (d1, L, f1.numerator, f1.denominator))
    ]
    l2 = [
        ('\\True Sau hai tuần, tổng chiều dài đường đã sửa chiếm $\\dfrac{%s}{%s}$ cả đoạn đường' % (f_done.numerator, f_done.denominator),
         'Đúng. Tổng chiều dài đã sửa sau hai tuần là $%s + %s = %s\\text{ (km)}$, chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ cả đoạn đường.' % (d1, d2, d1 + d2, d1 + d2, L, f_done.numerator, f_done.denominator)),
        ('Sau hai tuần, đội đã sửa xong hơn một nửa đoạn đường' if (f_done <= Fraction(1, 2)) else 'Sau hai tuần, đội mới sửa được chưa tới một nửa đoạn đường',
         'Sai. Tổng phần đường đã sửa sau hai tuần là $\\dfrac{%s}{%s}$ cả đoạn đường.' % (f_done.numerator, f_done.denominator))
    ]
    l3 = [
        ('\\True Đoạn đường còn lại chưa sửa dài $%s\\text{ km}$ và chiếm $\\dfrac{%s}{%s}$ cả đoạn đường' % (d_rem, f_rem.numerator, f_rem.denominator),
         'Đúng. Phần chưa sửa dài $%s - %s = %s\\text{ (km)}$, chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ cả đoạn đường.' % (L, d1 + d2, d_rem, d_rem, L, f_rem.numerator, f_rem.denominator)),
        ('Đoạn đường còn lại chưa sửa dài $%s\\text{ km}$ và chiếm $\\dfrac{%s}{%s}$ cả đoạn đường' % (d_rem + 2, f_rem.numerator, f_rem.denominator),
         'Sai. Đoạn đường còn lại dài $%s - (%s + %s) = %s\\text{ km}$.' % (L, d1, d2, d_rem))
    ]
    f_12 = Fraction(d1, d2)
    l4 = [
        ('\\True Phân số biểu thị quãng đường tuần thứ nhất làm được so với tuần thứ hai là $\\dfrac{%s}{%s}$' % (f_12.numerator, f_12.denominator),
         'Đúng. Quãng đường tuần thứ nhất so với tuần thứ hai bằng $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (d1, d2, f_12.numerator, f_12.denominator)),
        ('Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ là hai phân số bằng nhau' % (d1, L, d_rem, L),
         'Sai. Vì $%s \\neq %s$ nên hai phân số cùng mẫu dương này không bằng nhau.' % (d1, d_rem)) if d1 != d_rem else
        ('Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ là hai phân số bằng nhau' % (d1, L, d1 + d2, L),
         'Sai. Vì $%s \\neq %s$ nên hai phân số cùng mẫu dương này không bằng nhau.' % (d1, d1 + d2))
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
