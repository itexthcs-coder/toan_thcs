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

def bt_dang13_p2_b3_c4_hh6(self):
    a = randint(14, 24)
    b = randint(10, a - 2)
    d = random.choice([1, 2, 3])
    a_in = a - 2 * d
    b_in = b - 2 * d
    s_ngoai = a * b
    s_in = a_in * b_in
    s_vien = s_ngoai - s_in
    cv_in = 2 * (a_in + b_in)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.6,2.4);\n'
        '\\draw[line width=1pt] (0.4,0.4) rectangle (3.2,2.0);\n'
        '\\draw[line width=1pt, dashed] (0.4,2.0)--(0.4,2.4);\n'
        '\\node[below] at (1.8,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,1.2) {$%s\\text{ cm}$};\n'
        '\\node[above] at (0.2,2.4) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (a, b, d)
    )

    noidungcauhoi = (
        'Một hình chữ nhật lớn có chiều dài $%s\\text{ cm}$, chiều rộng $%s\\text{ cm}$. '
        'Phía bên trong có một khung viền đều rộng $%s\\text{ cm}$ bao quanh một hình chữ nhật nhỏ ở chính giữa (như hình vẽ). '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (a, b, d, tikz)
    )

    p1 = [
        ('\\True Chiều dài và chiều rộng của hình chữ nhật nhỏ ở giữa lần lượt là $%s\\text{ cm}$ và $%s\\text{ cm}$' % (a_in, b_in),
         'Đúng. Do bớt mỗi phía hai đầu viền rộng $%s\\text{ cm}$ nên kích thước hình chữ nhật nhỏ là $%s - 2 \\cdot %s = %s\\text{ (cm)}$ và $%s - 2 \\cdot %s = %s\\text{ (cm)}$.' % (d, a, d, a_in, b, d, b_in)),
        ('Chiều dài và chiều rộng của hình chữ nhật nhỏ ở giữa lần lượt là $%s\\text{ cm}$ và $%s\\text{ cm}$' % (a - d, b - d),
         'Sai. Viền rộng $%s\\text{ cm}$ ở cả hai đầu nên phải trừ đi $2 \\cdot %s = %s\\text{ (cm)}$, được $%s\\text{ cm}$ và $%s\\text{ cm}$.' % (d, d, 2 * d, a_in, b_in)),
    ]
    p2 = [
        ('\\True Chu vi của hình chữ nhật nhỏ ở giữa bằng $%s\\text{ cm}$' % cv_in,
         'Đúng. Chu vi hình chữ nhật nhỏ là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (a_in, b_in, cv_in)),
        ('Chu vi của hình chữ nhật nhỏ ở giữa bằng $%s\\text{ cm}$' % (2 * (a + b)),
         'Sai. Chu vi hình chữ nhật nhỏ là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (a_in, b_in, cv_in)),
    ]
    p3 = [
        ('\\True Diện tích hình chữ nhật nhỏ ở giữa bằng $%s\\text{ cm}^2$' % s_in,
         'Đúng. Diện tích hình chữ nhật nhỏ là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a_in, b_in, s_in)),
        ('Diện tích hình chữ nhật nhỏ ở giữa bằng $%s\\text{ cm}^2$' % ((a - d) * (b - d)),
         'Sai. Diện tích hình chữ nhật nhỏ phải là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a_in, b_in, s_in)),
    ]
    p4 = [
        ('\\True Diện tích phần khung viền xung quanh bằng $%s\\text{ cm}^2$' % s_vien,
         'Đúng. Diện tích phần khung viền là $%s \\cdot %s - %s = %s - %s = %s\\text{ (cm}^2\\text{)}$.' % (a, b, s_in, s_ngoai, s_in, s_vien)),
        ('Diện tích phần khung viền xung quanh bằng $%s\\text{ cm}^2$' % (s_vien - 4 * d * d),
         'Sai. Diện tích phần khung viền bằng diện tích hình chữ nhật lớn trừ hình chữ nhật nhỏ: $%s - %s = %s\\text{ (cm}^2\\text{)}$.' % (s_ngoai, s_in, s_vien)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
