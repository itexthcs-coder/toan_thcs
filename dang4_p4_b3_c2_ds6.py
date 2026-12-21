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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang4_p4_b3_c2_ds6(self):
    # Factor two numbers into prime factors: e.g. 36 and 105, or 70 and 115, or 60 and 140
    pool = [
        (36, [2, 2, 3, 3], [18, 9, 3, 1], "2^2 \\cdot 3^2"),
        (72, [2, 2, 2, 3, 3], [36, 18, 9, 3, 1], "2^3 \\cdot 3^2"),
        (84, [2, 2, 3, 7], [42, 21, 7, 1], "2^2 \\cdot 3 \\cdot 7"),
        (140, [2, 2, 5, 7], [70, 35, 7, 1], "2^2 \\cdot 5 \\cdot 7"),
    ]
    n1, ps1, qs1, fac1 = random.choice(pool)
    pool2 = [
        (70, [2, 5, 7], [35, 7, 1], "2 \\cdot 5 \\cdot 7"),
        (105, [3, 5, 7], [35, 7, 1], "3 \\cdot 5 \\cdot 7"),
        (115, [5, 23], [23, 1], "5 \\cdot 23"),
        (165, [3, 5, 11], [55, 11, 1], "3 \\cdot 5 \\cdot 11"),
    ]
    n2, ps2, qs2, fac2 = random.choice(pool2)
    while n1 == n2:
        n2, ps2, qs2, fac2 = random.choice(pool2)

    # Build column array strings
    col1_rows = ["%s & %s" % (n1, ps1[0])] + ["%s & %s" % (qs1[i], ps1[i + 1]) for i in range(len(ps1) - 1)] + ["1 & "]
    col2_rows = ["%s & %s" % (n2, ps2[0])] + ["%s & %s" % (qs2[i], ps2[i + 1]) for i in range(len(ps2) - 1)] + ["1 & "]

    noidungcauhoi = (
        "Phân tích các số sau ra thừa số nguyên tố theo sơ đồ cột:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $%s$.\n"
        "\\item $%s$.\n"
        "\\end{enumEX}"
        % (n1, n2)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta lập sơ đồ cột cho số $%s$:\\\\\n"
        "$\\begin{array}{r|l}\n%s\n\\end{array}$\\\\\n"
        "Vậy $%s = %s$.\n"
        "\\item Ta lập sơ đồ cột cho số $%s$:\\\\\n"
        "$\\begin{array}{r|l}\n%s\n\\end{array}$\\\\\n"
        "Vậy $%s = %s$.\n"
        "\\end{enumEX}"
        % (n1, " \\\\\n".join(col1_rows), n1, fac1, n2, " \\\\\n".join(col2_rows), n2, fac2)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
