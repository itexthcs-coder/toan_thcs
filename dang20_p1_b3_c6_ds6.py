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

def bt_dang20_p1_b3_c6_ds6(self):
    # Dạng 20: Tìm phân số thích hợp thay dấu "?" trong sơ đồ cộng 2 tầng (TikZ)
    while True:
        b = random.choice([5, 6, 7, 8, 9, 10])
        a1 = random.choice([i for i in range(-b + 1, b) if i != 0])
        a2 = random.choice([i for i in range(-b + 1, b) if i != 0 and i != -a1])
        top = a1 + a2
        mode = random.choice(['find_top', 'find_right'])
        if top != 0 and math.gcd(abs(top), b) == 1 and math.gcd(abs(a1), b) == 1 and math.gcd(abs(a2), b) == 1:
            break

    if mode == 'find_top':
        lbl_top = '?'
        lbl_left = '\\dfrac{%s}{%s}' % (a1, b)
        lbl_right = '\\dfrac{%s}{%s}' % (a2, b)
        fr_ans = Fraction(top, b)
        fr_w1 = Fraction(a1 - a2, b)
        sol_exp = 'Ô trên bằng tổng hai ô ở hàng dưới: $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (a1, b, a2, b, top, b)
    else:
        lbl_top = '\\dfrac{%s}{%s}' % (top, b)
        lbl_left = '\\dfrac{%s}{%s}' % (a1, b)
        lbl_right = '?'
        fr_ans = Fraction(a2, b)
        fr_w1 = Fraction(top + a1, b)
        sol_exp = 'Số ở ô dấu $?$ bằng số ở ô trên trừ đi số ở ô bên trái: $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (top, b, a1, b, a2, b)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1pt] (0,0)--(1.2,1.8)--(2.4,0);\n'
        '\\fill[white] (1.2,1.8) circle (0.55cm);\n'
        '\\draw[line width=1pt] (1.2,1.8) circle (0.55cm);\n'
        '\\node at (1.2,1.8) {$%s$};\n'
        '\\fill[white] (0,0) circle (0.55cm);\n'
        '\\draw[line width=1pt] (0,0) circle (0.55cm);\n'
        '\\node at (0,0) {$%s$};\n'
        '\\fill[white] (2.4,0) circle (0.55cm);\n'
        '\\draw[line width=1pt] (2.4,0) circle (0.55cm);\n'
        '\\node at (2.4,0) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (lbl_top, lbl_left, lbl_right)
    )

    da = '$\\dfrac{%s}{%s}$' % (fr_ans.numerator, fr_ans.denominator)
    cand_wrongs = [
        '$\\dfrac{%s}{%s}$' % (-fr_ans.numerator, fr_ans.denominator),
        '$\\dfrac{%s}{%s}$' % (fr_w1.numerator, fr_w1.denominator) if fr_w1.denominator > 1 else '$%s$' % fr_w1.numerator,
        '$\\dfrac{%s}{%s}$' % (fr_ans.numerator + 1, fr_ans.denominator),
        '$\\dfrac{%s}{%s}$' % (fr_ans.numerator - 1 if fr_ans.numerator != 1 else 2, fr_ans.denominator)
    ]
    wrongs = []
    for w in cand_wrongs:
        if w != da and w not in wrongs:
            wrongs.append(w)
        if len(wrongs) == 3:
            break
    off = 2
    while len(wrongs) < 3:
        fw = Fraction(fr_ans.numerator + off, fr_ans.denominator)
        w = '$%s$' % fw.numerator if fw.denominator == 1 else '$\\dfrac{%s}{%s}$' % (fw.numerator, fw.denominator)
        if w != da and w not in wrongs and fw != fr_ans:
            wrongs.append(w)
        off += 1

    list_1 = ['\\True ' + da] + wrongs
    random.shuffle(list_1)

    noidungcauhoi = ('Biết số trong ô tròn ở hàng trên bằng tổng của hai số trong hai ô ở hàng dưới trong sơ đồ sau. Phân số thích hợp thay cho dấu $?$ là\n%s' % (tikz))
    loigiai = ('%s' % (sol_exp))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
