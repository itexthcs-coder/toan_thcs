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

def bt_dang2_p2_b3_c4_hh6(self):
    r = randint(4, 12)
    h = randint(2, 8)
    d = r + h
    ncv = d + r
    cv = 2 * ncv
    s = d * r
    m = randint(2, 4)
    s_moi = (d + m) * (r + m)

    noidungcauhoi = (
        'Một hình chữ nhật có chu vi bằng $%s\\text{ cm}$ và chiều dài hơn chiều rộng $%s\\text{ cm}$. '
        'Xét tính đúng sai của các khẳng định sau:' % (cv, h)
    )

    p1 = [
        ('\\True Tổng của chiều dài và chiều rộng hình chữ nhật bằng $%s\\text{ cm}$' % ncv,
         'Đúng. Nửa chu vi (tổng chiều dài và chiều rộng) là $%s : 2 = %s\\text{ (cm)}$.' % (cv, ncv)),
        ('Tổng của chiều dài và chiều rộng hình chữ nhật bằng $%s\\text{ cm}$' % cv,
         'Sai. $%s\\text{ cm}$ là chu vi; tổng chiều dài và chiều rộng bằng nửa chu vi là $%s : 2 = %s\\text{ (cm)}$.' % (cv, cv, ncv)),
    ]
    p2 = [
        ('\\True Chiều dài của hình chữ nhật bằng $%s\\text{ cm}$' % d,
         'Đúng. Chiều dài hình chữ nhật là $(%s + %s) : 2 = %s\\text{ (cm)}$.' % (ncv, h, d)),
        ('Chiều dài của hình chữ nhật bằng $%s\\text{ cm}$' % (d + 2),
         'Sai. Chiều dài hình chữ nhật là $(%s + %s) : 2 = %s\\text{ (cm)}$.' % (ncv, h, d)),
    ]
    p3 = [
        ('\\True Diện tích của hình chữ nhật ban đầu bằng $%s\\text{ cm}^2$' % s,
         'Đúng. Chiều rộng là $%s - %s = %s\\text{ (cm)}$, nên diện tích là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (d, h, r, d, r, s)),
        ('Diện tích của hình chữ nhật ban đầu bằng $%s\\text{ cm}^2$' % (s + 2 * d),
         'Sai. Chiều rộng là $%s\\text{ cm}$, diện tích đúng là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (r, d, r, s)),
    ]
    p4 = [
        ('\\True Nếu tăng cả chiều dài và chiều rộng thêm $%s\\text{ cm}$ thì diện tích tăng thêm $%s\\text{ cm}^2$' % (m, s_moi - s),
         'Đúng. Kích thước mới là $%s\\text{ cm}$ và $%s\\text{ cm}$, diện tích mới là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$, tăng thêm $%s - %s = %s\\text{ (cm}^2\\text{)}$.' % (d + m, r + m, d + m, r + m, s_moi, s_moi, s, s_moi - s)),
        ('Nếu tăng cả chiều dài và chiều rộng thêm $%s\\text{ cm}$ thì diện tích chỉ tăng thêm $%s\\text{ cm}^2$' % (m, m * m),
         'Sai. Diện tích mới là $(%s + %s) \\cdot (%s + %s) = %s\\text{ (cm}^2\\text{)}$, tăng thêm $%s - %s = %s\\text{ (cm}^2\\text{)}$.' % (d, m, r, m, s_moi, s_moi, s, s_moi - s)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
