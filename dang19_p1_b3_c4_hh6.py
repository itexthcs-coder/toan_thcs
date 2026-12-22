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

def bt_dang19_p1_b3_c4_hh6(self):
    dang = random.choice(['hv_vien', 'hcn_thap'])
    if dang == 'hv_vien':
        a = random.randint(12, 24)
        d = random.choice([1, 2, 3])
        c_con = a - 2 * d
        dt = c_con * c_con
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) rectangle (2.6,2.6);\n'
            '\\draw[line width=1pt] (0.4,0.4) rectangle (2.2,2.2);\n'
            '\\draw[line width=1pt, dashed] (0.4,2.2)--(0.4,2.6);\n'
            '\\node[below] at (1.3,0) {$%s\\text{ cm}$};\n'
            '\\node[above] at (0.2,2.6) {$%s\\text{ cm}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % (a, d)
        )
        da = '$%s\\text{ cm}^2$' % (dt)
        pool = list(dict.fromkeys([v for v in [(a - d) ** 2, a * a - 4 * d, a * a, dt + 8] if v > 0 and v != dt]))
        s = ['$%s\\text{ cm}^2$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Từ một hình vuông cạnh $%s\\text{ cm}$, người ta tách ra một phần khung viền đều rộng $%s\\text{ cm}$ xung quanh (như hình vẽ). Diện tích của hình vuông nhỏ ở chính giữa bằng:\n%s' % (a, d, tikz))
        loigiai = ('Độ dài cạnh của hình vuông nhỏ ở giữa là: $%s - 2 \\cdot %s = %s\\text{ (cm)}$.\\\\Diện tích hình vuông nhỏ ở giữa là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a, d, c_con, c_con, c_con, dt))
    else:
        L = random.randint(14, 24)
        W = random.randint(8, 12)
        d = random.choice([1, 2])
        dt = (L - d) * (W - d)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) rectangle (3.6,2.2);\n'
            '\\draw[line width=1pt] (0,0.95)--(1.65,0.95)--(1.65,0) (1.95,0)--(1.95,0.95)--(3.6,0.95) (3.6,1.25)--(1.95,1.25)--(1.95,2.2) (1.65,2.2)--(1.65,1.25)--(0,1.25);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        da = '$%s\\text{ cm}^2$' % (dt)
        pool = list(dict.fromkeys([v for v in [L * W - d * (L + W), L * W, dt + 6, (L - 2 * d) * (W - 2 * d)] if v > 0 and v != dt]))
        s = ['$%s\\text{ cm}^2$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ được chia bởi hai dải chữ thập vuông góc cùng có bề rộng $%s\\text{ cm}$ (như hình vẽ). Tổng diện tích của $4$ hình chữ nhật nhỏ còn lại ở bốn góc bằng:\n%s' % (L, W, d, tikz))
        loigiai = ('Khi ghép $4$ hình chữ nhật nhỏ ở bốn góc lại với nhau, ta được một hình chữ nhật có chiều dài $%s - %s = %s\\text{ (cm)}$ và chiều rộng $%s - %s = %s\\text{ (cm)}$.\\\\Tổng diện tích của $4$ hình chữ nhật nhỏ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (L, d, L - d, W, d, W - d, L - d, W - d, dt))

    list_1 = ['\\True ' + str(da)] + s
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
