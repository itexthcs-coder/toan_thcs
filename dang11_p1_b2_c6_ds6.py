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

def bt_dang11_p1_b2_c6_ds6(self):
    # Dạng 11: Quy đồng mẫu hai phân số (gồm trường hợp có mẫu âm)
    pairs = [(4, 6), (6, 8), (6, 9), (8, 12), (9, 12), (10, 15)]
    b1, b2 = random.choice(pairs)
    a1 = random.choice([-5, -1, 1, 5, 7])
    while math.gcd(abs(a1), b1) != 1:
        a1 = 1
    a2 = random.choice([-7, -5, 5, 7])
    while math.gcd(abs(a2), b2) != 1:
        a2 = 1

    neg_den2 = random.choice([True, False])
    mc = math.lcm(b1, b2)
    tsp1 = mc // b1
    tsp2 = mc // b2

    if neg_den2:
        disp2 = '\\dfrac{%s}{-%s}' % (-a2, b2) if a2 < 0 else '\\dfrac{%s}{-%s}' % (a2, b2)
        # Mau am la -b2, tu la t2 -> dua ve mau duong la -t2 / b2
        t2_orig = -a2 if a2 < 0 else a2
        # -> phan so dang duong: (-t2_orig) / b2
        tu1_new = a1 * tsp1
        tu2_new = (-t2_orig) * tsp2
        step_neg = 'Đưa phân số có mẫu âm về mẫu dương: $\\dfrac{%s}{-%s} = \\dfrac{%s}{%s}$.\\\\' % (t2_orig, b2, -t2_orig, b2)
    else:
        disp2 = '\\dfrac{%s}{%s}' % (a2, b2)
        tu1_new = a1 * tsp1
        tu2_new = a2 * tsp2
        step_neg = ''

    da = '$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (tu1_new, mc, tu2_new, mc)
    cand = [
        '$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (tu1_new, mc, -tu2_new, mc),
        '$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (a1, mc, tu2_new, mc) if a1 != tu1_new else '$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (a1 * tsp2, mc, tu2_new, mc),
        '$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (tu1_new, mc, tu2_new + 1, mc),
        '$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (-tu1_new, mc, tu2_new, mc)
    ]
    distractors = []
    for c in cand:
        if c != da and c not in distractors:
            distractors.append(c)
        if len(distractors) == 3:
            break

    noidungcauhoi = ('Quy đồng mẫu hai phân số $\\dfrac{%s}{%s}$ và $%s$ (với mẫu số chung nhỏ nhất là $%s$) ta được' % (a1, b1, disp2, mc))
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('%sTìm mẫu chung là $\\text{BCNN}(%s, %s) = %s$.\\\\Thừa số phụ tương ứng là $%s : %s = %s$ và $%s : %s = %s$.\\\\Khi đó: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $%s = \\dfrac{%s}{%s}$.' % (step_neg, b1, b2, mc, mc, b1, tsp1, mc, b2, tsp2, a1, b1, tu1_new, mc, disp2, tu2_new, mc))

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
