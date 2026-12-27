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

def bt_dang8_p1_b2_c6_ds6(self):
    # Dạng 8: Nhận biết cách đọc đúng của hỗn số dương (hoặc viết hỗn số từ cách đọc)
    words = {1: 'một', 2: 'hai', 3: 'ba', 4: 'bốn', 5: 'năm', 6: 'sáu', 7: 'bảy', 8: 'tám', 9: 'chín'}
    q = random.choice([2, 3, 4, 5, 6, 7])
    b = random.choice([3, 4, 5, 7, 8, 9])
    r = random.choice([1, 2, 3, 4])
    while r >= b or math.gcd(r, b) != 1 or r == q:
        r = 1

    mode = random.choice(['doc', 'viet'])
    if mode == 'doc':
        da = '``' + words[q].capitalize() + ' ' + words[r] + ' phần ' + words[b] + '\'\''
        cand = [
            '``' + words[r].capitalize() + ' ' + words[q] + ' phần ' + words[b] + '\'\'',
            '``' + words[q].capitalize() + ' ' + words[b] + ' phần ' + words[r] + '\'\'',
            '``' + words[b].capitalize() + ' ' + words[r] + ' phần ' + words[q] + '\'\'',
            '``' + words[q].capitalize() + ' và ' + words[b] + ' phần ' + words[r] + '\'\''
        ]
        noidungcauhoi = ('Hỗn số dương $%s\\dfrac{%s}{%s}$ được đọc là' % (q, r, b))
        loigiai = ('Khi đọc hỗn số dương, ta đọc phần nguyên trước rồi đọc nối tiếp phần phân số.\\\\Hỗn số $%s\\dfrac{%s}{%s}$ đọc là: %s.' % (q, r, b, da))
    else:
        doc_str = words[q].capitalize() + ' ' + words[r] + ' phần ' + words[b]
        da = '$%s\\dfrac{%s}{%s}$' % (q, r, b)
        cand = [
            '$%s\\dfrac{%s}{%s}$' % (r, q, b),
            '$%s\\dfrac{%s}{%s}$' % (q, b, r),
            '$%s\\dfrac{%s}{%s}$' % (b, r, q),
            '$%s\\dfrac{%s}{%s}$' % (q + 1, r, b),
            '$%s\\dfrac{%s}{%s}$' % (q, r, b + 1)
        ]
        noidungcauhoi = ('Hỗn số dương đọc là ``%s\'\' được viết là' % (doc_str))
        loigiai = ('``%s\'\' gồm phần nguyên là $%s$ và phần phân số là $\\dfrac{%s}{%s}$, nên được viết là $%s\\dfrac{%s}{%s}$.' % (doc_str, q, r, b, q, r, b))

    distractors = []
    for c in cand:
        if c != da and c not in distractors:
            distractors.append(c)
        if len(distractors) == 3:
            break

    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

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
