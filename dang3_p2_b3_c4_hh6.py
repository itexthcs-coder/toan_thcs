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

def bt_dang3_p2_b3_c4_hh6(self):
    a = randint(6, 14)
    b = a + 2 * randint(2, 5)
    h = 2 * randint(3, 6)
    cb1 = h + randint(1, 3)
    cb2 = h + randint(2, 4)
    cv = a + b + cb1 + cb2
    tbc = (a + b) // 2
    s = tbc * h
    k = 2 * randint(2, 4)
    ds_tang = (k * h) // 2

    noidungcauhoi = (
        'Cho hình thang có đáy nhỏ dài $%s\\text{ cm}$, đáy lớn dài $%s\\text{ cm}$, chiều cao bằng $%s\\text{ cm}$ '
        'và hai cạnh bên lần lượt dài $%s\\text{ cm}$, $%s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau:' % (a, b, h, cb1, cb2)
    )

    p1 = [
        ('\\True Trung bình cộng độ dài hai đáy bằng $%s\\text{ cm}$' % tbc,
         'Đúng. Trung bình cộng hai đáy là $(%s + %s) : 2 = %s\\text{ (cm)}$.' % (a, b, tbc)),
        ('Trung bình cộng độ dài hai đáy bằng $%s\\text{ cm}$' % (a + b),
         'Sai. Tổng hai đáy là $%s + %s = %s\\text{ (cm)}$, trung bình cộng hai đáy là $%s : 2 = %s\\text{ (cm)}$.' % (a, b, a + b, a + b, tbc)),
    ]
    p2 = [
        ('\\True Chu vi của hình thang bằng $%s\\text{ cm}$' % cv,
         'Đúng. Chu vi hình thang là $%s + %s + %s + %s = %s\\text{ (cm)}$.' % (a, b, cb1, cb2, cv)),
        ('Chu vi của hình thang bằng $%s\\text{ cm}$' % (cv + h),
         'Sai. Chu vi bằng tổng bốn cạnh ngoài, không cộng chiều cao: $%s + %s + %s + %s = %s\\text{ (cm)}$.' % (a, b, cb1, cb2, cv)),
    ]
    p3 = [
        ('\\True Diện tích của hình thang bằng $%s\\text{ cm}^2$' % s,
         'Đúng. Diện tích hình thang là $\\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a, b, h, s)),
        ('Diện tích của hình thang bằng $%s\\text{ cm}^2$' % (2 * s),
         'Sai. Diện tích hình thang phải chia cho $2$: $\\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a, b, h, s)),
    ]
    p4 = [
        ('\\True Nếu tăng đáy lớn thêm $%s\\text{ cm}$ và giữ nguyên đáy nhỏ, chiều cao thì diện tích tăng thêm $%s\\text{ cm}^2$' % (k, ds_tang),
         'Đúng. Phần diện tích tăng thêm là diện tích hình tam giác có đáy $%s\\text{ cm}$ và chiều cao $%s\\text{ cm}$, bằng $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (k, h, k, h, ds_tang)),
        ('Nếu tăng đáy lớn thêm $%s\\text{ cm}$ và giữ nguyên đáy nhỏ, chiều cao thì diện tích tăng thêm $%s\\text{ cm}^2$' % (k, k * h),
         'Sai. Diện tích tăng thêm bằng $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$ (không phải $%s\\text{ cm}^2$).' % (k, h, ds_tang, k * h)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
