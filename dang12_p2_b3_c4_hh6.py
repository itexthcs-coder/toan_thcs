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


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_tf_question(noidungcauhoi, pairs):
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        chosen = [random.choice(p) for p in pairs]
        answers = [c[0] for c in chosen]
        if 1 <= count_true_answers(answers) <= 3:
            break

    random.shuffle(chosen)
    shuffled_answers = [c[0] for c in chosen]
    shuffled_solutions = [c[1] for c in chosen]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

def bt_dang12_p2_b3_c4_hh6(self):
    w1 = randint(4, 8)
    w2 = randint(5, 9)
    h1 = randint(2, 4)
    h2 = h1 + randint(3, 5)
    w_tong = w1 + w2
    s_tong = w_tong * h2 - w1 * (h2 - h1)
    cv = 2 * (w_tong + h2)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (P1) at (0,2.2); \\coordinate (P2) at (3.6,2.2);\n'
        '\\coordinate (P3) at (3.6,0); \\coordinate (P4) at (1.8,0);\n'
        '\\coordinate (P5) at (1.8,1.1); \\coordinate (P6) at (0,1.1);\n'
        '\\draw[line width=1pt] (P1)--(P2)--(P3)--(P4)--(P5)--(P6)--cycle;\n'
        '\\node[left] at (0,1.65) {$%s\\text{ cm}$};\n'
        '\\node[below] at (0.9,1.1) {$%s\\text{ cm}$};\n'
        '\\node[below] at (2.7,0) {$%s\\text{ cm}$};\n'
        '\\node[right] at (3.6,1.1) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (h1, w1, w2, h2)
    )

    noidungcauhoi = (
        'Cho đa giác phẳng có kích thước các cạnh vuông góc như hình vẽ dưới đây. '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % tikz
    )

    p1 = [
        ('\\True Độ dài cạnh nằm ngang ở phía trên của đa giác bằng $%s\\text{ cm}$' % w_tong,
         'Đúng. Tổng độ dài hai đoạn nằm ngang bên dưới là $%s + %s = %s\\text{ (cm)}$, bằng độ dài cạnh trên.' % (w1, w2, w_tong)),
        ('Độ dài cạnh nằm ngang ở phía trên của đa giác bằng $%s\\text{ cm}$' % (w_tong - 1),
         'Sai. Cạnh trên song song và bằng tổng hai đoạn nằm ngang đối diện: $%s + %s = %s\\text{ (cm)}$.' % (w1, w2, w_tong)),
    ]
    p2 = [
        ('\\True Chu vi của đa giác đã cho bằng $%s\\text{ cm}$' % cv,
         'Đúng. Đoạn thẳng đứng ở bậc khuyết dài $%s - %s = %s\\text{ (cm)}$. Chu vi bằng $%s + %s + %s + %s + %s + %s = %s\\text{ (cm)}$.' % (h2, h1, h2 - h1, h1, w1, h2 - h1, w2, h2, w_tong, cv)),
        ('Chu vi của đa giác đã cho bằng $%s\\text{ cm}$' % (cv - 2 * (h2 - h1)),
         'Sai. Chu vi phải cộng đủ cả $6$ cạnh của đa giác, bằng $%s\\text{ cm}$.' % cv),
    ]
    p3 = [
        ('\\True Diện tích của phần hình chữ nhật bên trái (kích thước $%s\\text{ cm} \\times %s\\text{ cm}$) là $%s\\text{ cm}^2$' % (w1, h1, w1 * h1),
         'Đúng. Diện tích phần bên trái là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (w1, h1, w1 * h1)),
        ('Diện tích của phần hình chữ nhật bên phải là $%s\\text{ cm}^2$' % (w2 * h1),
         'Sai. Phần bên phải có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ nên diện tích là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (w2, h2, w2, h2, w2 * h2)),
    ]
    p4 = [
        ('\\True Diện tích của toàn bộ đa giác bằng $%s\\text{ cm}^2$' % s_tong,
         'Đúng. Diện tích đa giác bằng $%s \\cdot %s + %s \\cdot %s = %s + %s = %s\\text{ (cm}^2\\text{)}$.' % (w1, h1, w2, h2, w1 * h1, w2 * h2, s_tong)),
        ('Diện tích của toàn bộ đa giác bằng $%s\\text{ cm}^2$' % (w_tong * h2),
         'Sai. $%s\\text{ cm}^2$ là diện tích hình chữ nhật bao ngoài; phải trừ đi phần khuyết $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$ để được $%s\\text{ cm}^2$.' % (w_tong * h2, w1, h2 - h1, w1 * (h2 - h1), s_tong)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
