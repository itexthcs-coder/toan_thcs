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

def bt_dang14_p2_b3_c4_hh6(self):
    c = randint(2, 6)
    cv = 10 * c
    dt_tong = 6 * c * c
    dt_hv_lon = 4 * c * c

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.6,2.4);\n'
        '\\draw[line width=1pt] (1.2,0)--(1.2,2.4) (2.4,0)--(2.4,2.4) (0,1.2)--(3.6,1.2);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho một hình chữ nhật lớn được ghép bởi $6$ hình vuông nhỏ cạnh $%s\\text{ cm}$ xếp thành $2$ hàng, mỗi hàng $3$ hình vuông (như hình vẽ). '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (c, tikz)
    )

    p1 = [
        ('\\True Trong hình vẽ có tất cả $8$ hình vuông' ,
         'Đúng. Có $6$ hình vuông nhỏ cạnh $%s\\text{ cm}$ và $2$ hình vuông lớn cạnh $%s\\text{ cm}$, tổng cộng $6 + 2 = 8$ hình vuông.' % (c, 2 * c)),
        ('Trong hình vẽ chỉ có tất cả $6$ hình vuông',
         'Sai. Ngoài $6$ hình vuông nhỏ cạnh $%s\\text{ cm}$ còn có $2$ hình vuông kích thước $2 \\times 2$ ô, nên có $8$ hình vuông.' % c),
    ]
    p2 = [
        ('\\True Chu vi của hình chữ nhật lớn bao ngoài bằng $%s\\text{ cm}$' % cv,
         'Đúng. Hình chữ nhật lớn có chiều dài $3 \\cdot %s = %s\\text{ (cm)}$ và chiều rộng $2 \\cdot %s = %s\\text{ (cm)}$, nên chu vi bằng $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (c, 3 * c, c, 2 * c, 3 * c, 2 * c, cv)),
        ('Chu vi của hình chữ nhật lớn bao ngoài bằng $%s\\text{ cm}$' % (24 * c),
         'Sai. Chu vi bao ngoài chỉ tính các cạnh biên gồm $10$ đoạn độ dài $%s\\text{ cm}$, bằng $%s\\text{ cm}$.' % (c, cv)),
    ]
    p3 = [
        ('\\True Tổng diện tích của cả hình lớn bằng $%s\\text{ cm}^2$' % dt_tong,
         'Đúng. Mỗi ô vuông nhỏ có diện tích $%s^2 = %s\\text{ (cm}^2\\text{)}$, nên tổng diện tích là $6 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (c, c * c, c * c, dt_tong)),
        ('Tổng diện tích của cả hình lớn bằng $%s\\text{ cm}^2$' % (8 * c * c),
         'Sai. Tổng diện tích bằng diện tích của $6$ ô vuông nhỏ ghép lại, tức là $6 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (c * c, dt_tong)),
    ]
    p4 = [
        ('\\True Diện tích của hình vuông lớn nhất có trong hình vẽ bằng $%s\\text{ cm}^2$' % dt_hv_lon,
         'Đúng. Hình vuông lớn nhất gồm $2 \\times 2$ ô vuông nhỏ nên có cạnh bằng $%s\\text{ cm}$, diện tích bằng $%s^2 = %s\\text{ (cm}^2\\text{)}$.' % (2 * c, 2 * c, dt_hv_lon)),
        ('Trong hình vẽ có tất cả $12$ hình chữ nhật (tính cả hình vuông)',
         'Sai. Số hình chữ nhật (gồm cả hình vuông) gồm: $6$ hình $1\\times 1$, $7$ hình $1\\times 2$ hoặc $2\\times 1$, $2$ hình $1\\times 3$, $2$ hình $2\\times 2$ và $1$ hình $2\\times 3$, tổng cộng $18$ hình.'),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
