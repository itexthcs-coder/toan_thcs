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

def bt_dang17_p2_b3_c4_hh6(self):
    combos = [
        (8, 6, 40, 16, 25000),
        (10, 6, 50, 25, 30000),
        (9, 6, 30, 9, 18000),
        (12, 8, 40, 16, 22000),
        (10, 5, 50, 25, 28000),
    ]
    d, r, g_cm, g_pct, gia_vien = random.choice(combos)
    s_phong = d * r
    s_gach = Fraction(g_pct, 100)
    so_vien = int(Fraction(s_phong) / s_gach)
    tien = so_vien * gia_vien
    s_gach_str = fmt_dec(s_gach)

    noidungcauhoi = (
        'Một gia đình muốn lát nền cho một căn phòng hình chữ nhật có chiều dài $%s\\text{ m}$, chiều rộng $%s\\text{ m}$. '
        'Loại gạch lát nền được chọn là gạch hình vuông cạnh $%s\\text{ cm}$ với giá $%s$ đồng mỗi viên (coi mạch vữa không đáng kể). '
        'Xét tính đúng sai của các khẳng định sau:' % (d, r, g_cm, fmt_int(gia_vien))
    )

    p1 = [
        ('\\True Diện tích nền của căn phòng bằng $%s\\text{ m}^2$' % s_phong,
         'Đúng. Diện tích nền phòng là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (d, r, s_phong)),
        ('Diện tích nền của căn phòng bằng $%s\\text{ m}^2$' % (2 * (d + r)),
         'Sai. $%s\\text{ m}$ là chu vi nền phòng; diện tích là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (2 * (d + r), d, r, s_phong)),
    ]
    p2 = [
        ('\\True Diện tích của một viên gạch lát nền bằng $%s\\text{ m}^2$' % s_gach_str,
         'Đúng. Đổi $%s\\text{ cm} = %s\\text{ m}$, diện tích một viên gạch là $%s^2 = %s\\text{ (m}^2\\text{)}$.' % (g_cm, fmt_dec(Fraction(g_cm, 100)), fmt_dec(Fraction(g_cm, 100)), s_gach_str)),
        ('Diện tích của một viên gạch lát nền bằng $%s\\text{ m}^2$' % fmt_dec(Fraction(g_cm, 100)),
         'Sai. Cạnh viên gạch bằng $%s\\text{ m}$ nên diện tích một viên gạch là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (fmt_dec(Fraction(g_cm, 100)), fmt_dec(Fraction(g_cm, 100)), fmt_dec(Fraction(g_cm, 100)), s_gach_str)),
    ]
    p3 = [
        ('\\True Số viên gạch cần dùng để lát kín nền phòng là $%s$ viên' % so_vien,
         'Đúng. Số viên gạch cần dùng là $%s : %s = %s$ (viên).' % (s_phong, s_gach_str, so_vien)),
        ('Số viên gạch cần dùng để lát kín nền phòng là $%s$ viên' % (so_vien // 2),
         'Sai. Số viên gạch cần dùng là $%s : %s = %s$ (viên).' % (s_phong, s_gach_str, so_vien)),
    ]
    p4 = [
        ('\\True Tổng số tiền mua gạch là $%s$ đồng' % fmt_int(tien),
         'Đúng. Tổng số tiền mua gạch là $%s \\cdot %s = %s$ (đồng).' % (so_vien, fmt_int(gia_vien), fmt_int(tien))),
        ('Tổng số tiền mua gạch là $%s$ đồng' % fmt_int(tien + 10 * gia_vien),
         'Sai. Tổng số tiền mua gạch là $%s \\cdot %s = %s$ (đồng).' % (so_vien, fmt_int(gia_vien), fmt_int(tien))),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
