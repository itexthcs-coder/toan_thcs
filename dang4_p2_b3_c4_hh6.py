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

def bt_dang4_p2_b3_c4_hh6(self):
    # Bộ Pitago cho tam giác vuông BEC: (ec, ad, bc)
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]
    ec, h, bc = random.choice(triples)
    ab = randint(6, 14)
    dc = ab + ec
    s_hcn = ab * h
    s_tamgiac = (ec * h) // 2
    s_thang = s_hcn + s_tamgiac
    cv = ab + bc + dc + h

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0); \\coordinate (E) at (2.0,0); \\coordinate (C) at (3.6,0);\n'
        '\\coordinate (B) at (2.0,2.0); \\coordinate (A) at (0,2.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(E);\n'
        '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
        '\\draw[line width=1pt] (0,1.78)--(0.22,1.78)--(0.22,2.0);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$}; \\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[below] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thang vuông $ABCD$ có đáy nhỏ $AB = %s\\text{ cm}$, đáy lớn $DC = %s\\text{ cm}$, chiều cao $AD = %s\\text{ cm}$ '
        'và cạnh bên $BC = %s\\text{ cm}$. Điểm $E$ trên cạnh $DC$ sao cho $ABED$ là hình chữ nhật (như hình vẽ). '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (ab, dc, h, bc, tikz)
    )

    p1 = [
        ('\\True Độ dài đoạn thẳng $EC$ bằng $%s\\text{ cm}$' % ec,
         'Đúng. Vì $ABED$ là hình chữ nhật nên $DE = AB = %s\\text{ (cm)}$, suy ra $EC = DC - DE = %s - %s = %s\\text{ (cm)}$.' % (ab, dc, ab, ec)),
        ('Độ dài đoạn thẳng $EC$ bằng $%s\\text{ cm}$' % (ec + 2),
         'Sai. $DE = AB = %s\\text{ (cm)}$ nên $EC = %s - %s = %s\\text{ (cm)}$.' % (ab, dc, ab, ec)),
    ]
    p2 = [
        ('\\True Chu vi của hình thang $ABCD$ bằng $%s\\text{ cm}$' % cv,
         'Đúng. Chu vi hình thang $ABCD$ là $AB + BC + DC + AD = %s + %s + %s + %s = %s\\text{ (cm)}$.' % (ab, bc, dc, h, cv)),
        ('Chu vi của hình thang $ABCD$ bằng $%s\\text{ cm}$' % (cv + h),
         'Sai. Chu vi hình thang là $%s + %s + %s + %s = %s\\text{ (cm)}$ (không cộng thêm $BE$).' % (ab, bc, dc, h, cv)),
    ]
    p3 = [
        ('\\True Diện tích của hình chữ nhật $ABED$ bằng $%s\\text{ cm}^2$' % s_hcn,
         'Đúng. Diện tích hình chữ nhật $ABED$ là $AB \\cdot AD = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (ab, h, s_hcn)),
        ('Diện tích của hình chữ nhật $ABED$ bằng $%s\\text{ cm}^2$' % (dc * h),
         'Sai. Hình chữ nhật $ABED$ có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ nên diện tích là $%s\\text{ cm}^2$.' % (ab, h, s_hcn)),
    ]
    p4 = [
        ('\\True Diện tích của hình thang $ABCD$ bằng $%s\\text{ cm}^2$' % s_thang,
         'Đúng. Diện tích hình thang $ABCD$ là $\\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$ (hoặc $%s + \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$).' % (ab, dc, h, s_thang, s_hcn, ec, h, s_thang)),
        ('Diện tích của hình thang $ABCD$ bằng $%s\\text{ cm}^2$' % (s_hcn + ec * h),
         'Sai. Diện tích hình thang $ABCD$ là $\\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (ab, dc, h, s_thang)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
