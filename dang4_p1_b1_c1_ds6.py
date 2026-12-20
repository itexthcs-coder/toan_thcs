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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang4_p1_b1_c1_ds6(self):
    ten_tap = random.choice(['M', 'P', 'A', 'H'])
    vals = random.sample(range(1, 16), 5)
    a1, a2, a3, a4, b1 = vals  # a1..a4 trong M, b1 ngoài M
    b2 = random.choice([v for v in range(1, 18) if v not in vals])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (2,1.1) ellipse (2.0 and 1.1);\n'
        '\\coordinate (P1) at (0.9,1.3);\n'
        '\\coordinate (P2) at (1.9,1.6);\n'
        '\\coordinate (P3) at (1.8,0.6);\n'
        '\\coordinate (P4) at (3.1,1.1);\n'
        '\\coordinate (Q1) at (4.4,1.7);\n'
        '\\coordinate (Q2) at (4.5,0.5);\n'
        '\\fill (P1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (P2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (P3) circle (1pt) node[right] {$%s$};\n'
        '\\fill (P4) circle (1pt) node[right] {$%s$};\n'
        '\\fill (Q1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (Q2) circle (1pt) node[right] {$%s$};\n'
        '\\node[left] at (0,1.1) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(a1), str(a2), str(a3), str(a4), str(b1), str(b2), ten_tap)
    )

    inside = [a1, a2, a3, a4]
    outside = [b1, b2]
    t1, t2 = random.sample(inside, 2)
    o1, o2 = outside[0], outside[1]

    da = '$%s \\in %s$ và $%s \\notin %s$' % (t1, ten_tap, o1, ten_tap)
    wrongs = [
        '$%s \\notin %s$ và $%s \\in %s$' % (t1, ten_tap, o1, ten_tap),
        '$%s \\in %s$ và $%s \\in %s$' % (t2, ten_tap, o2, ten_tap),
        '$%s \\notin %s$ và $%s \\notin %s$' % (t2, ten_tap, o1, ten_tap),
    ]
    list_1 = ['\\True ' + da] + wrongs
    random.shuffle(list_1)

    noidungcauhoi = ('Quan sát hình vẽ biểu diễn tập hợp $%s$ dưới đây và cho biết khẳng định nào sau đây đúng?\n%s' % (ten_tap, tikz))
    loigiai = ('Trên hình vẽ (sơ đồ Ven), các số nằm bên trong đường cong kín là các phần tử của tập $%s$: $%s, %s, %s, %s$. Các số nằm bên ngoài ($%s, %s$) không thuộc tập $%s$.\\\\Do đó $%s \\in %s$ và $%s \\notin %s$.' % (ten_tap, a1, a2, a3, a4, b1, b2, ten_tap, t1, ten_tap, o1, ten_tap))

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\choice \n'
        '{' + str(list_1[0]) + '}\n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
