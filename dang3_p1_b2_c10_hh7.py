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


def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang3_p1_b2_c10_hh7(self):
    hoi = random.choice(['mat_day', 'mat_ben', 'canh_ben'])
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0.4);\n'
        '\\coordinate (A) at (1.5,0);\n'
        '\\coordinate (C) at (3.4,0.8);\n'
        '\\coordinate (B1) at (0,3.0);\n'
        '\\coordinate (A1) at (1.5,2.6);\n'
        '\\coordinate (C1) at (3.4,3.4);\n'
        '\\draw[line width=1pt] (B)--(A)--(C)--(C1)--(B1)--cycle (B1)--(A1)--(C1) (A)--(A1);\n'
        '\\draw[line width=1pt, dashed] (B)--(C);\n'
        '\\fill (A) circle (1pt) node[below] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        "\\fill (A1) circle (1pt) node[above left] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[above left] {$B'$};\n"
        "\\fill (C1) circle (1pt) node[above right] {$C'$};\n"
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    if hoi == 'mat_day':
        noidungcauhoi = '''Quan sát hình lăng trụ đứng tam giác $ABC.A'B'C'$ dưới đây. Mặt nào sau đây là một mặt đáy của hình lăng trụ đứng đó?\n%s''' % tikz_code
        da = 'Tam giác $ABC$'
        s = ["Hình chữ nhật $ABB'A'$", "Hình chữ nhật $ACC'A'$", "Hình chữ nhật $BCC'B'$"]
        loigiai = '''Hình lăng trụ đứng tam giác $ABC.A'B'C'$ có hai mặt đáy là hai tam giác $ABC$ và $A'B'C'$; ba mặt bên là các hình chữ nhật $ABB'A'$, $ACC'A'$, $BCC'B'$.'''
    elif hoi == 'mat_ben':
        noidungcauhoi = '''Quan sát hình lăng trụ đứng tam giác $ABC.A'B'C'$ dưới đây. Mặt nào sau đây là một mặt bên của hình lăng trụ đứng đó?\n%s''' % tikz_code
        da = "Hình chữ nhật $ABB'A'$"
        s = ['Tam giác $ABC$', "Tam giác $A'B'C'$", "Hình tam giác $AB'C$"]
        loigiai = '''Ba mặt bên của hình lăng trụ đứng tam giác $ABC.A'B'C'$ là ba hình chữ nhật $ABB'A'$, $ACC'A'$ và $BCC'B'$.'''
    else:
        noidungcauhoi = '''Quan sát hình lăng trụ đứng tam giác $ABC.A'B'C'$ dưới đây. Đoạn thẳng nào sau đây là một cạnh bên của hình lăng trụ đứng đó?\n%s''' % tikz_code
        da = random.choice(["$AA'$", "$BB'$", "$CC'$"])
        s = ['$AB$', '$BC$', "$A'C'$"]
        loigiai = '''Ba cạnh bên của hình lăng trụ đứng tam giác $ABC.A'B'C'$ là $AA'$, $BB'$ và $CC'$; các đoạn $AB, BC, A'C'$ là các cạnh đáy.'''
    random.shuffle(s)
    opts = ['\\True ' + da] + s
    random.shuffle(opts)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(opts[0]) + '}\n' +
        '{' + str(opts[1]) + '}\n' +
        '{' + str(opts[2]) + '}\n' +
        '{' + str(opts[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
