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
from mpl_toolkits.mplot3d import Axes3D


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


def pack_short_ans(noidungcauhoi, kq_str, loigiai):
    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

def bt_dang5_p3_b3_c4_hh6(self):
    # (d1, d2, c, h) chính xác với S = d1*d2/2 = c*h
    data = [
        (30, 40, 25, 24),
        (12, 16, 10, 96 // 10),  # không, giữ số nguyên cho d1, d2, c, h!
        (60, 80, 50, 48),
        (15, 20, 12, 125 // 10),
    ]
    # Bộ nguyên chuẩn (nhân từ bộ Pitago (3,4,5)*k để h = (6*k * 8*k)/(2*5k) chia hết cho 5 -> k chia hết cho 5):
    # k = 5: (30, 40, 25, 24) -> cv = 100
    # k = 10: (60, 80, 50, 48) -> cv = 200
    # Bộ Pitago (5,12,13): (10*k, 24*k, 13*k), h = 120*k / 13 -> k = 13: (130, 312, 169, 120) -> cv = 676
    # Bộ Pitago (8,15,17): k = 17: (272, 510, 289, 240) -> lớn
    # Hoặc chọn dạng ngược: biết chu vi và chiều cao -> tính đường chéo còn lại khi biết đường chéo 1!
    # Cực kỳ đẹp với mọi bộ Pitago hoặc số đẹp: cho chu vi C = 4c, chiều cao h, đường chéo d1 -> tính d2 = 2*c*h/d1!
    combos = [
        (40, 8, 10, 16),     # c=10, cv=40, h=8 -> S=80 -> d1=10 -> d2=16
        (60, 12, 18, 20),    # c=15, cv=60, h=12 -> S=180 -> d1=18 -> d2=20
        (80, 15, 25, 24),    # c=20, cv=80, h=15 -> S=300 -> d1=25 -> d2=24
        (48, 10, 15, 16),    # c=12, cv=48, h=10 -> S=120 -> d1=15 -> d2=16
        (56, 12, 21, 16),    # c=14, cv=56, h=12 -> S=168 -> d1=21 -> d2=16
        (100, 24, 30, 40),   # c=25, cv=100, h=24 -> S=600 -> d1=30 -> d2=40
        (72, 14, 21, 24),    # c=18, cv=72, h=14 -> S=252 -> d1=21 -> d2=24
    ]
    cv, h, d1, d2 = random.choice(combos)
    c = cv // 4
    s = c * h

    noidungcauhoi = (
        'Một hình thoi có chu vi bằng $%s\\text{ cm}$, chiều cao bằng $%s\\text{ cm}$ và độ dài một đường chéo là $%s\\text{ cm}$. '
        'Độ dài đường chéo còn lại của hình thoi đó bằng bao nhiêu $\\text{cm}$?' % (cv, h, d1)
    )

    kq_str = str(d2)
    loigiai = (
        'Độ dài cạnh hình thoi là: $%s : 4 = %s\\text{ (cm)}$.\\\\ '
        'Diện tích hình thoi (tính theo công thức diện tích hình bình hành) là: $S = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\ '
        'Độ dài đường chéo còn lại là: $%s \\cdot 2 : %s = %s\\text{ (cm)}$.'
        % (cv, c, c, h, s, s, d1, d2)
    )
    return pack_short_ans(noidungcauhoi, kq_str, loigiai)
