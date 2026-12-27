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

def bt_dang19_p1_b2_c6_ds6(self):
    # Dạng 19: So sánh hỗn số dương và phân số lớn hơn 1
    q = random.choice([2, 3, 4])
    b1 = random.choice([3, 4, 5])
    r = random.choice([1, 2, 3])
    while r >= b1 or math.gcd(r, b1) != 1:
        r = 1
    t1 = q * b1 + r
    f1 = Fraction(t1, b1)

    b2 = random.choice([4, 5, 6, 8, 9])
    while b2 == b1:
        b2 = 6
    mc = math.lcm(b1, b2)
    t1_mc = t1 * (mc // b1)
    delta = random.choice([-2, -1, 1, 2])
    t2_mc = t1_mc + delta
    # Chon t2 sao cho t2/b2 cung khong chia het hoac chia het cho (mc // b2)?
    # Chuan: chon b2 la boi hoac cung mau chung, t2 = (t1_mc // (mc // b2)) +/- 1:
    t2 = q * b2 + random.choice([1, 2, b2 - 1])
    while Fraction(t2, b2) == f1 or math.gcd(t2, b2) != 1:
        t2 += 1
    f2 = Fraction(t2, b2)

    sign_right = '<' if f1 < f2 else '>'
    sign_wrong = '>' if f1 < f2 else '<'

    da = '$%s\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$' % (q, r, b1, sign_right, t2, b2)
    s1 = '$%s\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$' % (q, r, b1, sign_wrong, t2, b2)
    s2 = '$%s\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (q, r, b1, t2, b2)
    s3 = 'Không so sánh được vì một bên là hỗn số, một bên là phân số'

    noidungcauhoi = ('So sánh hỗn số $%s\\dfrac{%s}{%s}$ và phân số $\\dfrac{%s}{%s}$ ta được' % (q, r, b1, t2, b2))
    list_1 = ['\\True ' + da, s1, s2, s3]
    random.shuffle(list_1)

    loigiai = ('Đổi hỗn số $%s\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\Quy đồng hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ với mẫu chung $%s$:\\\\$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\Vì $%s %s %s$ nên $%s\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.' % (q, r, b1, t1, b1, t1, b1, t2, b2, mc, t1, b1, t1 * (mc // b1), mc, t2, b2, t2 * (mc // b2), mc, t1 * (mc // b1), sign_right, t2 * (mc // b2), q, r, b1, sign_right, t2, b2))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
