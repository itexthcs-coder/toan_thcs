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

def bt_dang4_p3_b1_c1_ds6(self):
    vals = random.sample(range(2, 25), 6)
    a1, a2, c1, c2, b1, b2 = vals
    tong_A = a1 + a2 + c1 + c2
    tong_B = c1 + c2 + b1 + b2
    hieu = tong_A - tong_B
    if hieu < 0:
        a1, a2, b1, b2 = b1, b2, a1, a2
        tong_A = a1 + a2 + c1 + c2
        tong_B = c1 + c2 + b1 + b2
        hieu = tong_A - tong_B

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (1.6,1.1) ellipse (1.6 and 1.0);\n'
        '\\draw[line width=1pt] (3.4,1.1) ellipse (1.6 and 1.0);\n'
        '\\coordinate (A1) at (0.6,1.4);\n'
        '\\coordinate (A2) at (0.7,0.7);\n'
        '\\coordinate (C1) at (2.4,1.4);\n'
        '\\coordinate (C2) at (2.4,0.8);\n'
        '\\coordinate (B1) at (4.0,1.4);\n'
        '\\coordinate (B2) at (3.9,0.7);\n'
        '\\fill (A1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (A2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (C1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (C2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (B1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (B2) circle (1pt) node[right] {$%s$};\n'
        '\\node[left] at (0,1.1) {$A$};\n'
        '\\node[right] at (5.0,1.1) {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(a1), str(a2), str(c1), str(c2), str(b1), str(b2))
    )

    noidungcauhoi = ('Quan sát hai tập hợp $A$ và $B$ biểu diễn trên sơ đồ Ven dưới đây. Gọi $S_A$ là tổng các phần tử của tập $A$, $S_B$ là tổng các phần tử của tập $B$. Giá trị của $S_A - S_B$ bằng bao nhiêu?\n%s' % tikz)
    dapan = '\\shortans[0]{$%s$}\n' % str(hieu)
    loigiai = ('Theo sơ đồ Ven, ta có $A = \\{%s; %s; %s; %s\\}$ và $B = \\{%s; %s; %s; %s\\}$.\\\\Tổng các phần tử của $A$ là $S_A = %s + %s + %s + %s = %s$.\\\\Tổng các phần tử của $B$ là $S_B = %s + %s + %s + %s = %s$.\\\\Vậy $S_A - S_B = %s - %s = %s$.' % (a1, a2, c1, c2, c1, c2, b1, b2, a1, a2, c1, c2, tong_A, c1, c2, b1, b2, tong_B, tong_A, tong_B, hieu))

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
