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

def bt_dang11_p1_b1_c1_ds6(self):
    ten_tap = random.choice(['M', 'H', 'P', 'K'])
    a = random.randint(3, 8)
    b = a + random.randint(4, 7)
    mode = random.choice(['lt_le', 'le_lt'])
    if mode == 'lt_le':
        cond = '%s < x \\le %s' % (a, b)
        in_set = list(range(a + 1, b + 1))
        notin_vals = [a - 1, a, b + 1, b + 2]
        # Hỏi khẳng định đúng: b \in M, a \notin M
        da = '$%s \\in %s$ và $%s \\notin %s$' % (b, ten_tap, a, ten_tap)
        wrongs = [
            '$%s \\in %s$ và $%s \\in %s$' % (a, ten_tap, b, ten_tap),
            '$%s \\notin %s$ và $%s \\in %s$' % (b, ten_tap, a, ten_tap),
            '$%s \\notin %s$ và $%s \\in %s$' % (b, ten_tap, b + 1, ten_tap),
        ]
        giai = 'Tập hợp $%s = \\{x \\in \\mathbb{N} \\mid %s < x \\le %s\\} = \\{%s\\}$.\\\\Do đó $%s \\in %s$ và $%s \\notin %s$.' % (ten_tap, a, b, '; '.join(str(v) for v in in_set), b, ten_tap, a, ten_tap)
    else:
        cond = '%s \\le x < %s' % (a, b)
        in_set = list(range(a, b))
        da = '$%s \\in %s$ và $%s \\notin %s$' % (a, ten_tap, b, ten_tap)
        wrongs = [
            '$%s \\in %s$ và $%s \\in %s$' % (a, ten_tap, b, ten_tap),
            '$%s \\notin %s$ và $%s \\in %s$' % (a, ten_tap, b, ten_tap),
            '$%s \\in %s$ và $%s \\notin %s$' % (a - 1, ten_tap, a, ten_tap),
        ]
        giai = 'Tập hợp $%s = \\{x \\in \\mathbb{N} \\mid %s \\le x < %s\\} = \\{%s\\}$.\\\\Do đó $%s \\in %s$ và $%s \\notin %s$.' % (ten_tap, a, b, '; '.join(str(v) for v in in_set), a, ten_tap, b, ten_tap)

    list_1 = ['\\True ' + da] + wrongs
    random.shuffle(list_1)
    noidungcauhoi = ('Cho tập hợp $%s = \\{x \\in \\mathbb{N} \\mid %s\\}$. Khẳng định nào sau đây đúng?' % (ten_tap, cond))

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\choice \n'
        '{' + str(list_1[0]) + '}\n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '\\loigiai{' + str(giai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
