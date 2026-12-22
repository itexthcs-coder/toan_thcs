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

def bt_dang13_p3_b3_c4_hh6(self):
    x_w = randint(1, 5)
    b_in = randint(6, 14)
    a_in = b_in + randint(3, 8)
    a = a_in + x_w
    b = b_in + x_w
    s_con = a_in * b_in

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.6,2.2);\n'
        '\\draw[line width=1pt] (0,0.95)--(1.65,0.95)--(1.65,0) (1.95,0)--(1.95,0.95)--(3.6,0.95) (3.6,1.25)--(1.95,1.25)--(1.95,2.2) (1.65,2.2)--(1.65,1.25)--(0,1.25);\n'
        '\\node[below] at (1.8,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,1.1) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (a, b)
    )

    noidungcauhoi = (
        'Một hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ bị chia bởi hai dải chữ thập vuông góc có cùng bề rộng là một số tự nhiên $x$ (đơn vị: $\\text{cm}$) như hình vẽ. '
        'Biết tổng diện tích của $4$ hình chữ nhật nhỏ còn lại ở bốn góc bằng $%s\\text{ cm}^2$. '
        'Tìm giá trị của $x$.\n%s' % (a, b, s_con, tikz)
    )

    kq_str = str(x_w)
    loigiai = (
        'Khi ghép $4$ hình chữ nhật nhỏ ở bốn góc lại với nhau, ta được một hình chữ nhật mới có chiều dài $(%s - x)\\text{ cm}$, '
        'chiều rộng $(%s - x)\\text{ cm}$ và diện tích bằng $%s\\text{ cm}^2$.\\\\ '
        'Hiệu giữa chiều dài và chiều rộng của hình chữ nhật mới là: $(%s - x) - (%s - x) = %s\\text{ (cm)}$.\\\\ '
        'Phân tích $%s = %s \\cdot %s$ (là tích hai số tự nhiên có hiệu bằng $%s$). '
        'Suy ra $%s - x = %s$, tức là $x = %s$.'
        % (a, b, s_con, a, b, a - b, s_con, a_in, b_in, a - b, a, a_in, x_w)
    )
    return pack_short_ans(noidungcauhoi, kq_str, loigiai)
